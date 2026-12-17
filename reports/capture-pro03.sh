#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
cd pro03-deploy
chmod +x deploy.sh
echo "=== deploy run 1 ==="
bash deploy.sh | tee ../reports/raw/pro03-deploy-run1.txt

cd ../pro02-publish
printf "print('hello from myapp v1.1.1')\n" > myapp/main.py
printf "1.1.1\n" > myapp/VERSION
echo "=== publish 1.1.1 ==="
bash publish.sh 1.1.1 | tee ../reports/raw/pro03-publish-1.1.1.txt

cd ../pro03-deploy
echo "=== deploy run 2 ==="
bash deploy.sh | tee ../reports/raw/pro03-deploy-run2.txt
