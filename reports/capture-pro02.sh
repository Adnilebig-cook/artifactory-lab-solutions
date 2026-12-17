#!/usr/bin/env bash
set -u
cd "$(dirname "$0")/../pro02-publish"
printf "print('hello from myapp v1.1.0')\n" > myapp/main.py
printf "1.1.0\n" > myapp/VERSION
chmod +x publish.sh
echo "=== publish 1.1.0 ==="
bash publish.sh 1.1.0 | tee ../reports/raw/pro02-publish-output.txt
sed 's/ArtifactoryLab2026!/WRONG_PASSWORD/' publish.sh > publish-bad.sh
echo "=== wrong password test ==="
set +e
bash publish-bad.sh 1.1.0 > ../reports/raw/pro02-wrong-password.txt 2>&1
code=$?
set -e
echo "exit code: $code" | tee -a ../reports/raw/pro02-wrong-password.txt
rm -f publish-bad.sh
