#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
PASS='ArtifactoryLab2026!'
BASE='http://localhost:8081/artifactory'
cd task06-build-app
printf "print('hello from myapp v1.2.0')\n" > myapp/main.py
printf "1.2.0\n" > myapp/VERSION
tar -czf myapp-1.2.0.tar.gz -C myapp .

echo "=== upload to dev ==="
curl -sS -u "admin:$PASS" -T myapp-1.2.0.tar.gz \
  "$BASE/myapp-dev-local/myapp/1.2.0/myapp-1.2.0.tar.gz" | tee ../reports/raw/pro08-dev-upload.json

echo "=== promote: download from dev ==="
curl -sS -u "admin:$PASS" -o promo.tar.gz \
  "$BASE/myapp-dev-local/myapp/1.2.0/myapp-1.2.0.tar.gz"
ls -la promo.tar.gz | tee ../reports/raw/pro08-promo-ls.txt

echo "=== upload promo to prod ==="
curl -sS -u "admin:$PASS" -T promo.tar.gz \
  "$BASE/myapp-prod-local/myapp/1.2.0/myapp-1.2.0.tar.gz" | tee ../reports/raw/pro08-prod-upload.json

curl -sS -u "admin:$PASS" "$BASE/api/storage/myapp-dev-local/myapp/1.2.0/myapp-1.2.0.tar.gz" > ../reports/raw/pro08-dev-storage.json
curl -sS -u "admin:$PASS" "$BASE/api/storage/myapp-prod-local/myapp/1.2.0/myapp-1.2.0.tar.gz" > ../reports/raw/pro08-prod-storage.json
dev_sha=$(grep -o '"sha256" : "[^"]*"' ../reports/raw/pro08-dev-storage.json | head -n 1 | cut -d'"' -f4)
prod_sha=$(grep -o '"sha256" : "[^"]*"' ../reports/raw/pro08-prod-storage.json | head -n 1 | cut -d'"' -f4)
promo_sha=$(shasum -a 256 promo.tar.gz | awk '{print $1}')
{
  echo "dev  sha256: $dev_sha"
  echo "prod sha256: $prod_sha"
  echo "promo sha256: $promo_sha"
  if [ "$dev_sha" = "$prod_sha" ] && [ "$dev_sha" = "$promo_sha" ]; then
    echo "RESULT: MATCH"
  else
    echo "RESULT: DIFFER"
  fi
} | tee ../reports/raw/pro08-sha.txt
