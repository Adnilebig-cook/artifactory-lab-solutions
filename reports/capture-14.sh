#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.."
PASS='ArtifactoryLab2026!'
cd task14-checksum
chmod +x checked-upload.sh
echo "=== good checksum upload ==="
bash checked-upload.sh | tee ../reports/raw/14-good.txt
sed 's/^SUM=.*/SUM="0000"/' checked-upload.sh > checked-upload-bad.sh
echo "=== bad checksum upload ==="
bash checked-upload-bad.sh | tee ../reports/raw/14-bad.txt
rm -f checked-upload-bad.sh
echo "=== stored checksum after rejected upload ==="
curl -sS -u "admin:$PASS" \
  http://localhost:8081/artifactory/api/storage/myapp-local/myapp/1.0.1-checked/myapp-1.0.1.tar.gz \
  | grep sha256 | sort -u | tee ../reports/raw/14-server-sha.txt
