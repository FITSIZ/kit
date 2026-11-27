#!/usr/bin/env bash
# Загрузка недостающих оригиналов в Timeweb Cloud Storage по tools/timeweb-upload-list.csv.
# План и правила — documents/STORAGE-PLAN.md.
#
# Ключи берутся ТОЛЬКО из переменных окружения и никуда не записываются:
#   AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY
# Пример (ключи подставьте из своего хранилища паролей или .env сайта):
#   set -a; source ~/fitsiz.ru/.env; set +a      # если там переменные с этими именами
#   DRY_RUN=1 tools/timeweb_upload.sh            # проверка без загрузки
#   tools/timeweb_upload.sh                      # загрузка
#   python3 tools/check_timeweb_upload.py        # проверка 62/62
#
# Только добавление: перед каждым файлом — HEAD публичного адреса; если объект уже есть, файл пропускается.
# Плюс rclone --ignore-existing. Существующие объекты не перезаписываются.
set -euo pipefail
cd "$(dirname "$0")/.."

: "${AWS_ACCESS_KEY_ID:?Нужна переменная AWS_ACCESS_KEY_ID}"
: "${AWS_SECRET_ACCESS_KEY:?Нужна переменная AWS_SECRET_ACCESS_KEY}"
command -v rclone >/dev/null || { echo "Нужен rclone"; exit 1; }

# Удалённое хранилище rclone описывается переменными окружения, без файла конфигурации.
export RCLONE_CONFIG_TW_TYPE=s3
export RCLONE_CONFIG_TW_PROVIDER=Other
export RCLONE_CONFIG_TW_ENV_AUTH=true
export RCLONE_CONFIG_TW_ENDPOINT=https://s3.twcstorage.ru
export RCLONE_CONFIG_TW_REGION=ru-1
export RCLONE_CONFIG_TW_ACL=public-read
BUCKET=fitsiz-storage
DRY=()
[ "${DRY_RUN:-0}" = "1" ] && DRY=(--dry-run) && echo "Режим проверки: ничего не загружается"

uploaded=0; skipped=0; failed=0
while IFS=$'\t' read -r path bytes md5 sha key url ctype; do
  [ "$path" = "repo_path" ] && continue
  [ -f "$path" ] || { echo "НЕТ ФАЙЛА $path"; failed=$((failed+1)); continue; }
  code=$(curl -s -o /dev/null -I -w "%{http_code}" "$url")
  if [ "$code" = "200" ]; then echo "ЕСТЬ, пропуск: $key"; skipped=$((skipped+1)); continue; fi
  case "$key" in *-[0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f].*) cache="public, max-age=31536000, immutable";; *) cache="public, max-age=86400";; esac
  if rclone copyto ${DRY[@]+"${DRY[@]}"} --s3-no-check-bucket --ignore-existing --s3-upload-cutoff 200M \
       --header-upload "Content-Type: $ctype" --header-upload "Cache-Control: $cache" \
       "$path" "tw:$BUCKET/$key" 2>&1 | sed 's/^/  /'; then
    echo "OK $key"; uploaded=$((uploaded+1))
  else
    echo "ОШИБКА $key"; failed=$((failed+1))
  fi
done < <(python3 -c "
import csv
for r in csv.reader(open('tools/timeweb-upload-list.csv', encoding='utf-8')): print('\t'.join(r))
")
echo "Итог: загружено ${uploaded}, уже было ${skipped}, ошибок ${failed}${DRY_RUN:+ (проверка без загрузки)}"
