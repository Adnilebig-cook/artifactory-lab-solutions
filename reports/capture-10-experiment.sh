#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
PASS='ArtifactoryLab2026!'
BASE='http://localhost:8081/artifactory'
URL="$BASE/myapp-local/myapp/1.0.0/myapp-1.0.0.tar.gz"

# task10 originally ran before pro01 removed version 1.0.0. For the report we
# temporarily put 1.0.0 back, replay the experiment, and remove it afterwards.
curl -sS -u "admin:$PASS" -T task06-build-app/myapp-1.0.0.tar.gz "$URL" > /dev/null

cd task09-download
curl -sS -u "admin:$PASS" -O "$URL"
before=$(shasum -a 256 myapp-1.0.0.tar.gz | awk '{print $1}')

echo "кусок мусора" >> myapp-1.0.0.tar.gz
after=$(shasum -a 256 myapp-1.0.0.tar.gz | awk '{print $1}')

rm -f myapp-1.0.0.tar.gz
curl -sS -u "admin:$PASS" -O "$URL"
restored=$(shasum -a 256 myapp-1.0.0.tar.gz | awk '{print $1}')

{
  echo "Before experiment:               $before"
  echo "After appending garbage:         $after"
  if [ "$before" != "$after" ]; then
    echo "RESULT: DIFFER (checksum changed)"
  else
    echo "RESULT: SAME"
  fi
  echo "After deleting and re-downloading: $restored"
  if [ "$before" = "$restored" ]; then
    echo "RESULT: MATCH (original restored)"
  else
    echo "RESULT: DIFFER"
  fi
} | tee ../reports/raw/10-experiment.txt

code=$(curl -sS -u "admin:$PASS" -X DELETE -o /dev/null -w "%{http_code}" "$BASE/myapp-local/myapp/1.0.0/")
echo "Temporary version 1.0.0 removed after experiment: HTTP $code" | tee -a ../reports/raw/10-experiment.txt
