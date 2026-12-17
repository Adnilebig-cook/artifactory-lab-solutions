#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
PASS='ArtifactoryLab2026!'
cd task06-build-app
for v in 1.0.2 1.0.3 1.0.4; do
  printf "print('hello from myapp v%s')\n" "$v" > myapp/main.py
  printf "%s\n" "$v" > myapp/VERSION
  tar -czf "myapp-$v.tar.gz" -C myapp .
  curl -sS -u "admin:$PASS" -T "myapp-$v.tar.gz" \
    "http://localhost:8081/artifactory/myapp-local/myapp/$v/myapp-$v.tar.gz" \
    > "../reports/raw/pro01-upload-$v.json"
  echo "published $v"
done
cd ../pro01-cleanup
chmod +x cleanup.sh
echo "=== cleanup.sh ==="
bash cleanup.sh | tee ../reports/raw/pro01-cleanup-output.txt
echo "=== versions after cleanup ==="
curl -sS -u "admin:$PASS" \
  http://localhost:8081/artifactory/api/storage/myapp-local/myapp/ \
  | grep uri | tee ../reports/raw/pro01-list-after.txt
