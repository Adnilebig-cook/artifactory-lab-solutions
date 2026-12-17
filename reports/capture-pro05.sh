#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.."
PASS='ArtifactoryLab2026!'

cd pro02-publish
printf "print('hello from myapp v1.2.0')\n" > myapp/main.py
printf "1.2.0\n" > myapp/VERSION
chmod +x publish.sh

echo "=== publish.sh changed password line ==="
grep -n 'ART_PASSWORD\|PASSWORD=' publish.sh | tee ../reports/raw/pro05-publish-line.txt

echo "=== run without ART_PASSWORD ==="
set +e
env -u ART_PASSWORD bash publish.sh 1.2.0 > ../reports/raw/pro05-no-env.txt 2>&1
code=$?
set -e
echo "exit code: $code" | tee -a ../reports/raw/pro05-no-env.txt
cat ../reports/raw/pro05-no-env.txt

echo "=== run with ART_PASSWORD ==="
export ART_PASSWORD="$PASS"
bash publish.sh 1.2.0 | tee ../reports/raw/pro05-with-env.txt

echo "=== setup ~/.netrc ==="
cat > "$HOME/.netrc" <<EOF
machine localhost
login admin
password $PASS
EOF
cp "$HOME/.netrc" "$HOME/_netrc"
chmod 600 "$HOME/.netrc" "$HOME/_netrc"

echo "=== curl -n (Git Bash curl) ==="
set +e
curl -n -sS http://localhost:8081/artifactory/api/repositories > ../reports/raw/pro05-curl-n.txt 2> ../reports/raw/pro05-curl-n.err
code=$?
set -e
echo "curl exit: $code" | tee -a ../reports/raw/pro05-curl-n.err
cat ../reports/raw/pro05-curl-n.txt
echo "--- stderr ---"
cat ../reports/raw/pro05-curl-n.err
