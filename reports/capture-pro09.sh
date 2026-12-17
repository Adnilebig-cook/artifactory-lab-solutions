#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.."
PASS='ArtifactoryLab2026!'
cd pro02-publish
printf "print('hello from myapp v1.3.0')\n" > myapp/main.py
printf "1.3.0\n" > myapp/VERSION
cd ../pro09-pipeline
chmod +x pipeline.sh
export ART_PASSWORD="$PASS"

echo "=== pipeline 1.3.0 ==="
bash pipeline.sh 1.3.0 | tee ../reports/raw/pro09-success.txt

echo "=== pipeline 9.9.9 (must fail) ==="
set +e
bash pipeline.sh 9.9.9 > ../reports/raw/pro09-failure.txt 2>&1
code=$?
set -e
echo "exit code: $code" | tee -a ../reports/raw/pro09-failure.txt
cat ../reports/raw/pro09-failure.txt
