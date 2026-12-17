#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
PASS='ArtifactoryLab2026!'
curl -sS -u "admin:$PASS" -X POST -H "Content-Type: text/plain" \
  -d 'items.find({"repo": "myapp-local", "name": {"$match": "myapp*"}})' \
  http://localhost:8081/artifactory/api/search/aql > reports/raw/15-aql1.json
curl -sS -u "admin:$PASS" -X POST -H "Content-Type: text/plain" \
  -d 'items.find({"repo": "myapp-local", "path": {"$match": "myapp/1.0.0*"}})' \
  http://localhost:8081/artifactory/api/search/aql > reports/raw/15-aql2.json
echo "AQL1:"; cat reports/raw/15-aql1.json
echo; echo "AQL2:"; cat reports/raw/15-aql2.json
