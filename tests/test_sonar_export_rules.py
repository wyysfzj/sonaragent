import importlib.util
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures" / "sonar"


def load_module():
    module_path = ROOT / "scripts" / "sonar_export_rules.py"
    spec = importlib.util.spec_from_file_location("sonar_export_rules", module_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_script_module(module_name, script_name):
    module_path = ROOT / "scripts" / script_name
    spec = importlib.util.spec_from_file_location(module_name, module_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class FakeSonarClient:
    def __init__(self, pages):
        self.pages = pages
        self.calls = []

    def get_json(self, path, params):
        self.calls.append((path, dict(params)))
        key = (path, params.get("p", 1))
        if path == "/api/qualityprofiles/search":
            return json.loads((FIXTURES / "internal_qualityprofiles_search.json").read_text())
        return self.pages[key]


class RoutingSonarClient:
    def __init__(self, routes):
        self.routes = routes
        self.calls = []

    def get_json(self, path, params):
        self.calls.append((path, dict(params)))
        route = self.routes.get(path)
        if route is None:
            raise RuntimeError(f"unexpected route: {path}")
        if callable(route):
            return route(params)
        return route


class SonarExportRulesTests(unittest.TestCase):
    def test_public_default_rules_load_successfully(self):
        module = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            default_dir = tmp_path / "default"
            out_dir = tmp_path / "rules"

            import_rc = module.main([
                "import-public-snapshot",
                "--input",
                str(FIXTURES / "public_jvm_rules_snapshot.json"),
                "--out-dir",
                str(default_dir),
            ])
            self.assertEqual(import_rc, 0)

            export_rc = module.main([
                "export",
                "--source",
                "public",
                "--languages",
                "java,kotlin,groovy,scala",
                "--default-rules-dir",
                str(default_dir),
                "--out-dir",
                str(out_dir),
            ])
            self.assertEqual(export_rc, 0)

            active = json.loads((out_dir / "normalized" / "active-rules.json").read_text())
            languages = {rule["language"] for rule in active["rules"]}
            self.assertEqual(languages, {"java", "kotlin", "groovy", "scala"})
            self.assertTrue((out_dir / "distilled" / "sonar-rules-summary.md").exists())

    def test_committed_public_default_pack_is_upgraded_and_traceable(self):
        pack_dir = ROOT / ".ai-governance" / "sonar" / "default-rules"
        metadata_text = (pack_dir / "metadata.json").read_text()
        metadata = json.loads(metadata_text)
        raw = json.loads((pack_dir / "public-jvm-rules.raw.json").read_text())
        normalized = json.loads((pack_dir / "public-jvm-rules.normalized.json").read_text())
        summary = (pack_dir / "public-jvm-rules.summary.md").read_text()

        self.assertGreater(metadata["rule_count"], 100)
        self.assertEqual(metadata["rule_count"], len(normalized["rules"]))
        self.assertEqual(metadata["rule_count"], len(raw["rules"]))
        self.assertEqual(set(metadata["counts_by_language"]), {"java", "kotlin", "groovy", "scala"})
        self.assertTrue(all(count > 0 for count in metadata["counts_by_language"].values()))
        self.assertEqual(
            metadata["provenance"].get("snapshot_role"),
            "committed_public_default_pack",
        )
        self.assertIn("SonarCloud", metadata["provenance"].get("provenance_notes", ""))
        self.assertNotIn("offline_fallback_seed", metadata_text)
        self.assertNotIn("offline_fallback_seed", json.dumps(raw.get("provenance", {})))
        self.assertFalse(metadata["normal_development_requires_public_internet"])
        self.assertIn("public SonarCloud rules API", raw["provenance"].get("provenance_notes", ""))
        self.assertIn("# Sonar Rules Summary", summary)
        self.assertIn("## Java", summary)
        self.assertIn("## Kotlin", summary)
        self.assertIn("## Groovy", summary)
        self.assertIn("## Scala", summary)

    def test_committed_public_active_kb_matches_default_pack(self):
        default_dir = ROOT / ".ai-governance" / "sonar" / "default-rules"
        rules_dir = ROOT / ".ai-governance" / "sonar" / "rules"
        metadata = json.loads((default_dir / "metadata.json").read_text())
        active = json.loads((rules_dir / "normalized" / "active-rules.json").read_text())
        sync_report = json.loads((rules_dir / "evidence" / "sync-report.json").read_text())

        def active_counts_by(field):
            counts = {}
            for rule in active["rules"]:
                key = str(rule[field])
                counts[key] = counts.get(key, 0) + 1
            return dict(sorted(counts.items()))

        self.assertEqual(active["source"]["source_type"], "public-default")
        self.assertEqual(sync_report["source_type"], "public-default")
        self.assertFalse(sync_report["fallback"]["used"])
        self.assertGreater(metadata["rule_count"], 100)
        self.assertEqual(len(active["rules"]), metadata["rule_count"])
        self.assertEqual(active_counts_by("language"), metadata["counts_by_language"])
        self.assertEqual(active_counts_by("severity"), metadata["counts_by_severity"])
        self.assertEqual(sync_report["rule_counts_by_language"], metadata["counts_by_language"])
        self.assertEqual(sync_report["rule_counts_by_severity"], metadata["counts_by_severity"])

    def test_import_public_snapshot_accepts_json_xml_and_csv(self):
        module = load_module()
        inputs = [
            ("json", FIXTURES / "public_jvm_rules_snapshot.json"),
            ("xml", FIXTURES / "public_jvm_rules_snapshot.xml"),
            ("csv", FIXTURES / "public_jvm_rules_snapshot.csv"),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            for expected_format, input_path in inputs:
                out_dir = tmp_path / expected_format
                metadata = module.import_public_snapshot(input_path, out_dir)
                self.assertEqual(metadata["snapshot_format"], expected_format)
                self.assertEqual(metadata["rule_count"], 4)
                self.assertEqual(set(metadata["languages"]), {"java", "kotlin", "groovy", "scala"})
                active = json.loads((out_dir / "public-jvm-rules.normalized.json").read_text())
                self.assertEqual(len(active["rules"]), 4)
                self.assertTrue((out_dir / "public-jvm-rules.summary.md").exists())

    def test_internal_api_fixture_rules_normalize_correctly(self):
        module = load_module()
        fixture = json.loads((FIXTURES / "internal_rules_search_java.json").read_text())
        normalized = module.normalize_rules(
            fixture["rules"],
            source_type="internal",
            languages=["java"],
            language_key_by_name={"java": "java"},
            sonar_url="https://sonarqube.internal.example",
            project_key="demo",
            profile_key="java-profile-internal",
        )

        self.assertEqual([rule["key"] for rule in normalized["rules"]], ["java:S112", "java:S2095"])
        self.assertEqual(normalized["rules"][1]["severity"], "BLOCKER")
        self.assertEqual(normalized["source"]["sonar_url"], "redacted-internal")

    def test_auto_mode_falls_back_to_public_default_when_internal_config_missing(self):
        module = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            default_dir = tmp_path / "default"
            out_dir = tmp_path / "rules"
            module.main([
                "import-public-snapshot",
                "--input",
                str(FIXTURES / "public_jvm_rules_snapshot.json"),
                "--out-dir",
                str(default_dir),
            ])
            config = {
                "mode": "auto",
                "languages": ["java", "kotlin"],
                "public_default_rules_dir": str(default_dir),
                "output_dir": str(out_dir),
                "internal": {
                    "sonar_url_env": "MISSING_SONAR_HOST_URL",
                    "token_env": "MISSING_SONAR_TOKEN",
                    "project_key_env": "MISSING_SONAR_PROJECT_KEY",
                    "profile_keys": [],
                    "allow_fallback_to_public_default": True,
                },
            }
            config_path = tmp_path / "config.json"
            config_path.write_text(json.dumps(config))

            rc = module.main(["export", "--source", "auto", "--config", str(config_path)])
            self.assertEqual(rc, 0)
            report = json.loads((out_dir / "evidence" / "sync-report.json").read_text())
            self.assertEqual(report["source_type"], "public-default")
            self.assertTrue(report["fallback"]["used"])

    def test_auto_mode_uses_internal_rules_when_config_complete(self):
        module = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "rules"
            pages = {
                ("/api/rules/search", 1): json.loads((FIXTURES / "internal_rules_search_java.json").read_text())
            }
            client = FakeSonarClient(pages)
            config = module.ExportConfig(
                source="auto",
                languages=["java"],
                output_dir=out_dir,
                sonar_url="https://sonarqube.internal.example",
                token="redaction-target",
                project_key="demo",
                profile_keys=[],
                allow_fallback=True,
            )

            result = module.export_rules(config, client=client)

            self.assertEqual(result["source_type"], "internal")
            active = json.loads((out_dir / "normalized" / "active-rules.json").read_text())
            self.assertEqual(len(active["rules"]), 2)
            self.assertIn("/api/qualityprofiles/search", [call[0] for call in client.calls])

    def test_project_profile_precedence_wins_over_explicit_profiles(self):
        module = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "rules"
            routes = {
                "/api/languages/list": {"languages": []},
                "/api/qualityprofiles/search": {
                    "profiles": [
                        {"key": "project-java-profile", "language": "java", "name": "Project Java"}
                    ]
                },
                "/api/rules/search": lambda params: {
                    "paging": {"pageIndex": 1, "pageSize": 500, "total": 1},
                    "rules": [
                        {
                            "key": "java:S112",
                            "lang": "java",
                            "name": str(params.get("qprofile")),
                            "severity": "MAJOR",
                        }
                    ],
                },
            }
            client = RoutingSonarClient(routes)
            config = module.ExportConfig(
                source="internal",
                languages=["java"],
                output_dir=out_dir,
                sonar_url="https://sonarqube.internal.example",
                token="redaction-target",
                project_key="demo",
                profile_keys=["explicit-java-profile"],
            )

            module.export_rules(config, client=client)

            rule_calls = [params for path, params in client.calls if path == "/api/rules/search"]
            self.assertEqual([call["qprofile"] for call in rule_calls], ["project-java-profile"])

    def test_explicit_profiles_used_when_project_profiles_missing(self):
        module = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "rules"
            routes = {
                "/api/languages/list": {"languages": []},
                "/api/qualityprofiles/search": {"profiles": []},
                "/api/rules/search": lambda params: {
                    "paging": {"pageIndex": 1, "pageSize": 500, "total": 1},
                    "rules": [
                        {
                            "key": "java:S112",
                            "lang": "java",
                            "name": str(params.get("qprofile")),
                            "severity": "MAJOR",
                        }
                    ],
                },
            }
            client = RoutingSonarClient(routes)
            config = module.ExportConfig(
                source="internal",
                languages=["java"],
                output_dir=out_dir,
                sonar_url="https://sonarqube.internal.example",
                token="redaction-target",
                project_key="demo",
                profile_keys=["explicit-java-profile"],
            )

            module.export_rules(config, client=client)

            rule_calls = [params for path, params in client.calls if path == "/api/rules/search"]
            self.assertEqual([call["qprofile"] for call in rule_calls], ["explicit-java-profile"])

    def test_internal_language_keys_are_detected_from_api(self):
        module = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "rules"
            routes = {
                "/api/languages/list": json.loads((FIXTURES / "internal_languages.json").read_text()),
                "/api/rules/search": lambda params: {
                    "paging": {"pageIndex": 1, "pageSize": 500, "total": 1},
                    "rules": [
                        {
                            "key": "kotlin:S100",
                            "lang": params["languages"],
                            "name": "Detected language rule",
                            "severity": "MAJOR",
                        }
                    ],
                },
            }
            client = RoutingSonarClient(routes)
            config = module.ExportConfig(
                source="internal",
                languages=["kotlin"],
                output_dir=out_dir,
                sonar_url="https://sonarqube.internal.example",
                token="redaction-target",
                profile_keys=["kotlin-profile"],
            )

            module.export_rules(config, client=client)

            rule_calls = [params for path, params in client.calls if path == "/api/rules/search"]
            self.assertEqual([call["languages"] for call in rule_calls], ["kotlin-internal"])

    def test_language_key_overrides_beat_detected_keys(self):
        module = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "rules"
            routes = {
                "/api/languages/list": json.loads((FIXTURES / "internal_languages.json").read_text()),
                "/api/rules/search": lambda params: {
                    "paging": {"pageIndex": 1, "pageSize": 500, "total": 1},
                    "rules": [
                        {
                            "key": "kotlin:S100",
                            "lang": params["languages"],
                            "name": "Override language rule",
                            "severity": "MAJOR",
                        }
                    ],
                },
            }
            client = RoutingSonarClient(routes)
            config = module.ExportConfig(
                source="internal",
                languages=["kotlin"],
                output_dir=out_dir,
                sonar_url="https://sonarqube.internal.example",
                token="redaction-target",
                profile_keys=["kotlin-profile"],
                language_key_by_name={"kotlin": "override-kotlin"},
            )

            module.export_rules(config, client=client)

            rule_calls = [params for path, params in client.calls if path == "/api/rules/search"]
            self.assertEqual([call["languages"] for call in rule_calls], ["override-kotlin"])

    def test_internal_language_detection_failure_is_reported(self):
        module = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "rules"
            routes = {
                "/api/languages/list": lambda _params: (_ for _ in ()).throw(
                    RuntimeError("language endpoint unavailable")
                ),
                "/api/rules/search": lambda params: {
                    "paging": {"pageIndex": 1, "pageSize": 500, "total": 1},
                    "rules": [
                        {
                            "key": "java:S112",
                            "lang": params["languages"],
                            "name": "Fallback language rule",
                            "severity": "MAJOR",
                        }
                    ],
                },
            }
            client = RoutingSonarClient(routes)
            config = module.ExportConfig(
                source="internal",
                languages=["java"],
                output_dir=out_dir,
                sonar_url="https://sonarqube.internal.example",
                token="redaction-target",
                profile_keys=["java-profile"],
            )

            report = module.export_rules(config, client=client)

            self.assertTrue(
                any("language key detection failed" in warning.lower() for warning in report["warnings"])
            )
            sync_report = json.loads((out_dir / "evidence" / "sync-report.json").read_text())
            self.assertEqual(sync_report["warnings"], report["warnings"])

    def test_language_filtering_works_for_jvm_languages(self):
        module = load_module()
        snapshot = json.loads((FIXTURES / "public_jvm_rules_snapshot.json").read_text())
        normalized = module.normalize_rules(
            snapshot["rules"],
            source_type="public-default",
            languages=["java", "scala"],
            language_key_by_name={"java": "java", "scala": "scala"},
        )
        self.assertEqual({rule["language"] for rule in normalized["rules"]}, {"java", "scala"})

    def test_sonarcloud_sys_tags_are_preserved_as_tags(self):
        module = load_module()
        raw_rules = [
            {
                "key": "java:S1451",
                "lang": "java",
                "name": "Track lack of copyright and license headers",
                "severity": "BLOCKER",
                "type": "CODE_SMELL",
                "sysTags": ["convention"],
            }
        ]
        normalized = module.normalize_rules(
            raw_rules,
            source_type="public-default",
            languages=["java"],
            language_key_by_name={"java": "java"},
        )
        self.assertEqual(normalized["rules"][0]["tags"], ["convention"])

    def test_language_key_overrides_work(self):
        module = load_module()
        raw_rules = [
            {
                "key": "groovy:S1192",
                "lang": "grvy",
                "name": "String literals should not be duplicated",
                "severity": "MINOR",
                "type": "CODE_SMELL",
            }
        ]
        normalized = module.normalize_rules(
            raw_rules,
            source_type="internal",
            languages=["groovy"],
            language_key_by_name={"groovy": "grvy"},
        )
        self.assertEqual(normalized["rules"][0]["language"], "groovy")

    def test_token_redaction_works(self):
        module = load_module()
        text = module.redact_text("token=redaction-target url=https://sonarqube.internal.example", ["redaction-target"])
        self.assertNotIn("redaction-target", text)
        self.assertIn("[REDACTED]", text)

    def test_pagination_is_handled(self):
        module = load_module()
        calls = []

        def fetch_page(page, page_size):
            calls.append((page, page_size))
            rules = [{"key": f"java:S{page}", "lang": "java", "name": str(page), "severity": "MAJOR"}]
            return {"paging": {"pageIndex": page, "pageSize": 1, "total": 3}, "rules": rules}

        items = module.fetch_paginated(fetch_page, item_key="rules", page_size=1)

        self.assertEqual([item["key"] for item in items], ["java:S1", "java:S2", "java:S3"])
        self.assertEqual(calls, [(1, 1), (2, 1), (3, 1)])

    def test_distilled_markdown_summaries_are_generated(self):
        module = load_module()
        snapshot = json.loads((FIXTURES / "public_jvm_rules_snapshot.json").read_text())
        normalized = module.normalize_rules(
            snapshot["rules"],
            source_type="public-default",
            languages=["java"],
            language_key_by_name={"java": "java"},
        )
        markdown = module.render_rules_summary(normalized)
        self.assertIn("## Java", markdown)
        self.assertIn("java:S112", markdown)

    def test_validation_fails_clearly_when_no_usable_rules_exist(self):
        module = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            rules_dir = Path(tmp) / "rules"
            (rules_dir / "normalized").mkdir(parents=True)
            (rules_dir / "normalized" / "active-rules.json").write_text(
                json.dumps({"source": {}, "rules": []})
            )
            rc = module.main(["validate", "--rules-dir", str(rules_dir)])
            self.assertEqual(rc, 1)

    def test_validate_fails_when_generated_files_are_missing(self):
        module = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            default_dir = tmp_path / "default"
            out_dir = tmp_path / "rules"
            module.import_public_snapshot(FIXTURES / "public_jvm_rules_snapshot.json", default_dir)
            module.export_rules(
                module.ExportConfig(
                    source="public",
                    languages=["java", "kotlin", "groovy", "scala"],
                    output_dir=out_dir,
                    default_rules_dir=default_dir,
                )
            )
            (out_dir / "distilled" / "high-risk-rules.md").unlink()

            errors = module.validate_rules_dir(out_dir)

            self.assertTrue(any("high-risk-rules.md" in error for error in errors))

    def test_validate_fails_when_grouped_files_are_stale(self):
        module = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            default_dir = tmp_path / "default"
            out_dir = tmp_path / "rules"
            module.import_public_snapshot(FIXTURES / "public_jvm_rules_snapshot.json", default_dir)
            module.export_rules(
                module.ExportConfig(
                    source="public",
                    languages=["java", "kotlin", "groovy", "scala"],
                    output_dir=out_dir,
                    default_rules_dir=default_dir,
                )
            )
            (out_dir / "normalized" / "active-rules.by-language.json").write_text("{}\n")

            errors = module.validate_rules_dir(out_dir)

            self.assertTrue(any("active-rules.by-language.json" in error for error in errors))

    def test_pull_issues_from_fixture_filters_and_writes_markdown(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "issues.json"
            markdown = Path(tmp) / "issues.md"
            proc = subprocess.run(
                [
                    "python3",
                    str(ROOT / "scripts" / "sonar_pull_issues.py"),
                    "--from-file",
                    str(FIXTURES / "internal_issues_search.json"),
                    "--out",
                    str(out),
                    "--markdown-out",
                    str(markdown),
                    "--languages",
                    "java",
                ],
                cwd=ROOT,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            issues = json.loads(out.read_text())["issues"]
            self.assertEqual([issue["language"] for issue in issues], ["java"])
            self.assertIn("java:S112", markdown.read_text())

    def test_verify_no_new_issues_passes_when_latest_adds_no_blocking_severity(self):
        proc = subprocess.run(
            [
                "python3",
                str(ROOT / "scripts" / "sonar_verify_no_new_issues.py"),
                "--baseline",
                str(FIXTURES / "baseline_issues.json"),
                "--latest",
                str(FIXTURES / "latest_issues.json"),
                "--fail-on",
                "BLOCKER,CRITICAL,MAJOR",
            ],
            cwd=ROOT,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("No new matching issues", proc.stdout)

    def test_auto_mode_no_fallback_fails_without_internal_config(self):
        module = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            default_dir = tmp_path / "default"
            out_dir = tmp_path / "rules"
            module.import_public_snapshot(FIXTURES / "public_jvm_rules_snapshot.json", default_dir)
            config = {
                "mode": "auto",
                "languages": ["java"],
                "public_default_rules_dir": str(default_dir),
                "output_dir": str(out_dir),
                "internal": {
                    "sonar_url_env": "MISSING_SONAR_HOST_URL",
                    "token_env": "MISSING_SONAR_TOKEN",
                    "project_key_env": "MISSING_SONAR_PROJECT_KEY",
                    "profile_keys": [],
                    "allow_fallback_to_public_default": False,
                },
            }
            config_path = tmp_path / "config.json"
            config_path.write_text(json.dumps(config))

            rc = module.main(["export", "--source", "auto", "--config", str(config_path), "--no-fallback"])

            self.assertEqual(rc, 1)
            self.assertFalse((out_dir / "normalized" / "active-rules.json").exists())

    def test_verify_no_new_issues_fails_for_new_major_by_default(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            baseline = tmp_path / "baseline.json"
            latest = tmp_path / "latest.json"
            baseline.write_text(json.dumps({"issues": []}))
            latest.write_text(
                json.dumps(
                    {
                        "issues": [
                            {
                                "key": "ISSUE-NEW",
                                "rule": "java:S112",
                                "severity": "MAJOR",
                                "component": "demo:src/main/java/App.java",
                                "line": 12,
                                "language": "java",
                            }
                        ]
                    }
                )
            )

            proc = subprocess.run(
                [
                    "python3",
                    str(ROOT / "scripts" / "sonar_verify_no_new_issues.py"),
                    "--baseline",
                    str(baseline),
                    "--latest",
                    str(latest),
                ],
                cwd=ROOT,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=False,
            )

            self.assertEqual(proc.returncode, 1)
            self.assertIn("java:S112", proc.stderr)

    def test_pull_issues_live_mode_applies_language_key_overrides(self):
        module = load_script_module("sonar_pull_issues", "sonar_pull_issues.py")

        class FakeIssueClient:
            def __init__(self):
                self.calls = []

            def get_json(self, path, params):
                self.calls.append((path, dict(params)))
                return {
                    "paging": {"pageIndex": 1, "pageSize": 500, "total": 1},
                    "issues": [
                        {
                            "key": "ISSUE-GROOVY",
                            "rule": "grvy:S1192",
                            "severity": "MAJOR",
                            "component": "demo:src/main/groovy/App.groovy",
                            "status": "OPEN",
                        }
                    ],
                }

        fake = FakeIssueClient()
        module.SonarApiClient = lambda _url, _token: fake
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "issues.json"
            os.environ["SONAR_TOKEN_TEST"] = "redaction-target"
            try:
                rc = module.main(
                    [
                        "--sonar-url",
                        "https://sonarqube.internal.example",
                        "--token-env",
                        "SONAR_TOKEN_TEST",
                        "--project-key",
                        "demo",
                        "--languages",
                        "groovy",
                        "--out",
                        str(out),
                    ]
                )
            finally:
                os.environ.pop("SONAR_TOKEN_TEST", None)

            self.assertEqual(rc, 0)
            self.assertEqual(fake.calls[0][1]["languages"], "grvy")
            issues = json.loads(out.read_text())["issues"]
            self.assertEqual(issues[0]["language"], "groovy")


if __name__ == "__main__":
    unittest.main()
