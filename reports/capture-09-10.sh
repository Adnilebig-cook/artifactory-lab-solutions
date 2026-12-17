#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
PASS='ArtifactoryLab2026!'
URL='http://localhost:8081/artifactory/myapp-local/myapp/1.0.0/myapp-1.0.0.tar.gz'

(cd task09-download && curl -sS -u "admin:$PASS" -O "$URL" && ls -la myapp-1.0.0.tar.gz) > reports/raw/09-ls.txt
cat reports/raw/09-ls.txt

local_sum=$(cd task09-download && shasum -a 256 myapp-1.0.0.tar.gz | awk '{print $1}')
remote_sum=$(curl -sS -u "admin:$PASS" \
  http://localhost:8081/artifactory/api/storage/myapp-local/myapp/1.0.0/myapp-1.0.0.tar.gz \
  | grep -o '"sha256" : "[^"]*"' | head -n 1 | cut -d'"' -f4)

{
  echo "Local sha256:       $local_sum"
  echo "Artifactory sha256: $remote_sum"
  if [ "$local_sum" = "$remote_sum" ]; then
    echo "RESULT: MATCH"
  else
    echo "RESULT: DIFFER"
  fi
} | tee reports/raw/10-sha256.txt
