#!/usr/bin/env bash
# Удаление объектов из Timeweb Cloud Storage строго по списку tools/timeweb-delete-list.txt.
# Решение владельца от 28.11.2026: убрать из кита 18 исходников светофильтров.
#
# Ключи — только из переменных окружения AWS_ACCESS_KEY_ID и AWS_SECRET_ACCESS_KEY, никуда не записываются.
# По умолчанию DRY_RUN=1: печатает список и проверяет, ничего не удаляет.
#   DRY_RUN=1 tools/timeweb_delete.sh     # проверка
#   DRY_RUN=0 tools/timeweb_delete.sh     # удаление
# После удаления: HEAD каждого удалённого ключа должен вернуть 403/404, а все оставшиеся
# объекты из tools/timeweb-upload-list.csv (status=active) — 200.
set -euo pipefail
cd "$(dirname "$0")/.."
LIST=tools/timeweb-delete-list.txt
BASE=https://s3.twcstorage.ru/fitsiz-storage
DRY_RUN="${DRY_RUN:-1}"

: "${AWS_ACCESS_KEY_ID:?Нужна переменная AWS_ACCESS_KEY_ID}"
: "${AWS_SECRET_ACCESS_KEY:?Нужна переменная AWS_SECRET_ACCESS_KEY}"
command -v rclone >/dev/null || { echo "Нужен rclone"; exit 1; }
export RCLONE_CONFIG_TW_TYPE=s3 RCLONE_CONFIG_TW_PROVIDER=Other RCLONE_CONFIG_TW_ENV_AUTH=true
export RCLONE_CONFIG_TW_ENDPOINT=https://s3.twcstorage.ru RCLONE_CONFIG_TW_REGION=ru-1

# Защита: в списке только исходники светофильтров, без filter-inside, эскиза PANORAMIC и обзорного листа.
n=0
while read -r key; do
  [ -z "$key" ] && continue
  case "$key" in
    brand-kit/v1/downloads/filter-layouts/*|brand-kit/v1/images/filter-layouts/*) ;;
    *) echo "СТОП: ключ вне filter-layouts: $key"; exit 1 ;;
  esac
  case "$key" in *filter-inside*|*eskiz-bokovogo-okna*|*filters-overview*) echo "СТОП: защищённый ключ в списке: $key"; exit 1 ;; esac
  n=$((n+1))
done < "$LIST"
[ "$n" = "18" ] || { echo "СТОП: в списке $n ключей, ожидалось 18"; exit 1; }

# Защита: на эти ключи нет ссылок в текущей версии репозитория (кроме служебных списков).
if git grep -n -F -f <(sed "s|^|$BASE/|" "$LIST") -- . ':!tools/timeweb-upload-list.csv' ':!tools/timeweb-delete-list.txt' ':!documents/STORAGE-PLAN.md' ':!llms-full.txt' >/dev/null; then
  echo "СТОП: на удаляемые объекты ещё есть ссылки в репозитории:"; git grep -n -F -f <(sed "s|^|$BASE/|" "$LIST") -- . ':!tools/timeweb-upload-list.csv' ':!tools/timeweb-delete-list.txt' ':!documents/STORAGE-PLAN.md' ':!llms-full.txt'; exit 1
fi

echo "Ключей к удалению: $n"
while read -r key; do
  [ -z "$key" ] && continue
  code=$(curl -s -o /dev/null -I -w "%{http_code}" "$BASE/$key")
  if [ "$DRY_RUN" = "0" ]; then
    rclone deletefile "tw:fitsiz-storage/$key" && echo "удалён ($code→) $key"
  else
    echo "будет удалён (сейчас HTTP $code): $key"
  fi
done < "$LIST"

[ "$DRY_RUN" = "0" ] || { echo "Проверка без удаления. Для удаления: DRY_RUN=0 tools/timeweb_delete.sh"; exit 0; }

echo "Проверка после удаления…"
bad=0
while read -r key; do
  [ -z "$key" ] && continue
  code=$(curl -s -o /dev/null -I -w "%{http_code}" "$BASE/$key")
  case "$code" in 403|404) ;; *) echo "ОСТАЛСЯ ($code): $key"; bad=$((bad+1));; esac
done < "$LIST"
python3 tools/check_timeweb_upload.py || bad=$((bad+1))
[ "$bad" = "0" ] && echo "Готово: 18 удалены, остальные объекты на месте." || { echo "Есть расхождения: $bad"; exit 1; }
