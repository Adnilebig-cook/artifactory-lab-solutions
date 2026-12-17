#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.."
DEV='DeveloperLab2026!'
ADMIN='ArtifactoryLab2026!'
cd pro04-permissions
echo "test" > test.txt
URL='http://localhost:8081/artifactory/myapp-local/developer-test/test.txt'
echo "=== developer upload ==="
curl -sS -u "developer:$DEV" -T test.txt -w "\nHTTP-код: %{http_code}\n" "$URL" | tee ../reports/raw/pro04-upload.txt
echo "=== developer delete ==="
curl -sS -u "developer:$DEV" -X DELETE -w "\nHTTP-код: %{http_code}\n" "$URL" | tee ../reports/raw/pro04-delete.txt
echo "=== admin cleanup ==="
curl -sS -u "admin:$ADMIN" -X DELETE -w "\nHTTP-код: %{http_code}\n" "$URL" | tee ../reports/raw/pro04-admin-cleanup.txt
