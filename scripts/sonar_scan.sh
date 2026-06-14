#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage: scripts/sonar_scan.sh [scanner args...]

Runs local Sonar analysis when scanner configuration is available.

Detection order:
  1. Maven wrapper or Maven project
  2. Gradle wrapper or Gradle project
  3. plain sonar-scanner

Environment variables such as SONAR_HOST_URL, SONAR_TOKEN, and SONAR_PROJECT_KEY
are passed through to the selected scanner by the underlying tool.
USAGE
}

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  usage
  exit 0
fi

if [[ -x ./mvnw ]]; then
  exec ./mvnw sonar:sonar "$@"
fi

if [[ -f pom.xml ]] && command -v mvn >/dev/null 2>&1; then
  exec mvn sonar:sonar "$@"
fi

if [[ -x ./gradlew ]]; then
  exec ./gradlew sonar "$@"
fi

if [[ -f build.gradle || -f build.gradle.kts || -f settings.gradle || -f settings.gradle.kts ]] && command -v gradle >/dev/null 2>&1; then
  exec gradle sonar "$@"
fi

if command -v sonar-scanner >/dev/null 2>&1; then
  exec sonar-scanner "$@"
fi

cat >&2 <<'ERROR'
No supported Sonar scanner was found.

Install or configure one of:
- Maven with sonar:sonar
- Gradle with the Sonar task
- sonar-scanner
ERROR
exit 127
