#!/usr/bin/env bash
# publish.sh — упаковка и публикация артефакта с проверкой результата
# Использование: ./publish.sh <версия>
set -euo pipefail

VERSION="${1:?Использование: ./publish.sh <версия>}"
PASSWORD="${ART_PASSWORD:?Задайте переменную ART_PASSWORD}"
REPO="myapp-local"
ART_URL="http://localhost:8081/artifactory"
ART_NAME="myapp-$VERSION.tar.gz"

# 0. Проверяем, что собираем именно запрошенную версию
if [[ "$(cat myapp/VERSION)" != "$VERSION" ]]; then
  echo "Ошибка: в myapp/VERSION указана версия $(cat myapp/VERSION), запрошена $VERSION" >&2
  exit 1
fi

# 1. ВПИШИТЕ команду упаковки каталога myapp в архив $ART_NAME
#    (вы делали это в задании 6):
tar -czf "$ART_NAME" -C myapp .

# 2. Загружаем и запоминаем HTTP-код ответа
CODE=$(curl -s -u "admin:$PASSWORD" -o /dev/null -w "%{http_code}" \
  -T "$ART_NAME" \
  "$ART_URL/$REPO/myapp/$VERSION/$ART_NAME")

# 3. ВПИШИТЕ код успешной загрузки:
if [[ "$CODE" == "201" ]]; then
  echo "Опубликовано: $REPO/myapp/$VERSION/$ART_NAME"
else
  echo "Ошибка публикации: HTTP $CODE" >&2
  exit 1
fi

# 4. Бонус: скачиваем обратно и сверяем sha256 (задания 9–10)
TMP_ARCHIVE=$(mktemp)
curl -fsS -u "admin:$PASSWORD" -o "$TMP_ARCHIVE" \
  "$ART_URL/$REPO/myapp/$VERSION/$ART_NAME"
LOCAL_SUM=$(shasum -a 256 "$ART_NAME" | awk '{print $1}')
DOWNLOADED_SUM=$(shasum -a 256 "$TMP_ARCHIVE" | awk '{print $1}')
rm -f "$TMP_ARCHIVE"
if [[ "$LOCAL_SUM" != "$DOWNLOADED_SUM" ]]; then
  echo "Ошибка: sha256 скачанного файла не совпал" >&2
  exit 1
fi
echo "sha256 проверен: $LOCAL_SUM"
