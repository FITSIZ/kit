# План: оригиналы изображений только в Timeweb Cloud Storage

**Статус: выполнен 27.11.2026.** Владелец загрузил 62 файла скриптом `tools/timeweb_upload.sh`; проверка `tools/check_timeweb_upload.py` — 62/62 (HEAD 200, размер, ETag = MD5, Content-Type). Оригиналы убраны из текущей версии репозитория, ссылки ведут в Timeweb, в `media/previews/` — WebP до 900 px. Ключей доступа в этом документе и в репозитории нет.

## Зачем

Сейчас оригиналы фото и макетов хранятся и в репозитории, и (частично) в Timeweb. Цель — один источник оригиналов: Timeweb Cloud Storage. В репозитории остаются данные, карточки, лёгкие WebP-превью и ссылки на Timeweb.

## Что есть сейчас (27.11.2026, коммит c8adf30 и новее)

| Показатель | Значение |
| --- | --- |
| Рабочая копия репозитория | ≈ 230 МБ, 431 файл |
| Файлы в `media/` | 126 файлов, ≈ 199 МБ |
| Из них уже есть в Timeweb байт в байт (MD5 = ETag) | 64 файла, 82,2 МБ |
| Нет в Timeweb | **62 файла, 116,9 МБ** — список в [tools/timeweb-upload-list.csv](../tools/timeweb-upload-list.csv) |
| Репозиторий без `media/` | ≈ 30,6 МБ (из них PDF-каталоги 13,4 + 4,9 МБ) |
| Превью WebP 896×640 для галерей | 0,96 МБ, `products/catalog-assets/previews/` |
| История Git | ≈ 244 МБ — не меняется (переписывание истории не планируется) |

## Подключение к Timeweb на этом Mac

Проверено без вывода ключей: `aws` и `s3cmd` не установлены; `rclone` установлен, но настроенных удалённых хранилищ нет; MCP-сервера Timeweb в Claude Code нет. Подключение, о котором говорил владелец, нужно назвать: профиль, скрипт или панель Timeweb. Ниже — вариант через `rclone`, если владелец настроит его сам (ключи вводятся только в `rclone config`, не в чат и не в репозиторий):

```bash
rclone config create timeweb s3 provider=Other endpoint=https://s3.twcstorage.ru acl=public-read
# ключи доступа владелец вводит интерактивно: rclone config update timeweb access_key_id … secret_access_key …
```

### Готовые скрипты

- [tools/timeweb_upload.sh](../tools/timeweb_upload.sh) — загрузка по списку. Ключи только из переменных окружения `AWS_ACCESS_KEY_ID` и `AWS_SECRET_ACCESS_KEY`, rclone настраивается переменными (`RCLONE_CONFIG_TW_*`), файл конфигурации не создаётся. Перед каждым файлом — HEAD: если объект уже есть, файл пропускается; плюс `--ignore-existing`. `DRY_RUN=1` — проверка без загрузки.
- [tools/check_timeweb_upload.py](../tools/check_timeweb_upload.py) — проверка 62/62: HEAD 200, `Content-Length`, `ETag` = MD5, `Content-Type`.

Бакет `fitsiz-storage`, endpoint `https://s3.twcstorage.ru`, регион `ru-1`.

Ключи на Mac владельца лежат в `~/fitsiz.ru/.env.migration` под именами `TIMEWEB_S3_ENDPOINT`, `TIMEWEB_S3_REGION`, `TIMEWEB_S3_BUCKET`, `TIMEWEB_S3_ACCESS_KEY`, `TIMEWEB_S3_SECRET_KEY` (значения в репозиторий не попадают). Запуск:

```bash
cd ~/fitsiz-kit && set -a && source ~/fitsiz.ru/.env.migration && set +a \
  && export AWS_ACCESS_KEY_ID="$TIMEWEB_S3_ACCESS_KEY" AWS_SECRET_ACCESS_KEY="$TIMEWEB_S3_SECRET_KEY" \
  && DRY_RUN=1 tools/timeweb_upload.sh
```

## Что загрузить

62 файла из [tools/timeweb-upload-list.csv](../tools/timeweb-upload-list.csv). Для каждого указаны путь в репозитории, размер, MD5, SHA-256, ключ в бакете, публичный URL и Content-Type.

Схема ключей — та же, что у уже загруженных объектов (бакет `fitsiz-storage`, префикс `brand-kit/v1/`):

| Что | Ключ |
| --- | --- |
| Фото позиции | `brand-kit/v1/images/<slug>/<имя>.png` (как `images/element-classic/filter-inside.png`) |
| Общие для нескольких позиций | `brand-kit/v1/images/shared/<вид>-<SHA-256[:12]>.png` (как `images/shared/helmet-three-quarter-74cb9e02cc5f.png`) |
| Макеты светофильтров | `brand-kit/v1/images/filter-layouts/…`, PDF — `brand-kit/v1/downloads/filter-layouts/…` |
| Обзор светофильтров | `brand-kit/v1/images/misc/filters-overview.jpg` |

Имена с пробелами, кириллицей и подчёркиваниями переведены в латиницу и дефисы с суффиксом SHA-256[:12], например `FLIP BASE (100E).pdf` → `downloads/filter-layouts/flip-base-100e-0bb554f554a4.pdf`. Совпадений ключей нет. Проверка HEAD на все 62 целевых адреса: объектов ещё нет (хранилище отвечает 403 на отсутствующий ключ).

Заголовки:

- `Content-Type` — из столбца `content_type` (47 PNG, 3 JPEG, 12 PDF).
- `Cache-Control: public, max-age=31536000, immutable` — для имён с хешем; `public, max-age=86400` — для остальных.
- Доступ — публичное чтение, как у существующих объектов.

Пример загрузки одного файла (без перезаписи существующих):

```bash
rclone copyto --s3-no-check-bucket --ignore-existing \
  --header-upload "Cache-Control: public, max-age=86400" \
  "media/products/FSC-FB101/photos/front.png" "timeweb:fitsiz-storage/brand-kit/v1/images/flip-base/front.png"
```

Всю партию можно загрузить по CSV одним скриптом; файлы меньше 200 МБ `rclone` отправляет одной частью, поэтому ETag объекта равен MD5 файла.

## Как проверить загрузку

Для каждой строки CSV:

1. `HEAD public_url` → 200.
2. `Content-Length` = `bytes`.
3. `ETag` = `md5`.
4. `Content-Type` = `content_type`.

Скрипт проверки — расширение `tools/check_links.py --external`; загрузка считается выполненной только при 62/62.

## Что меняется в репозитории (отдельным коммитом после проверки)

1. В `product.json` у каждого изображения появляется прямая ссылка Timeweb: для галерей она уже есть (`gallery[].url`), для остальных фото и макетов добавляется поле `url` рядом с прежним локальным путём. Характеристики не меняются.
2. Для всех изображений — превью WebP ≤ 900 px в `products/catalog-assets/previews/` (уже есть 86 для галерей, добавятся остальные, ≈ 5–8 МБ).
3. Карточки `README.md`, `media/README.md`, выгрузки (`tools/build_exports.py`), каталог (`tools/build_catalog.py`), `llms-full.txt` (`tools/build_llms.py`) ссылаются на Timeweb и превью.
4. Папка `media/` с оригиналами удаляется из текущей версии (в истории Git файлы остаются).
5. Проверки: `tools/check_links.py` — 0 битых, все ссылки Timeweb 200, выгрузки совпадают с `product.json`.

**Ожидаемый размер рабочей копии после:** ≈ 37–40 МБ (≈ 22–25 МБ, если PDF-каталоги тоже перенести в Timeweb и оставить ссылки).

## Откат

- Загрузка в Timeweb только добавляет новые ключи (`--ignore-existing`), существующие объекты не перезаписываются. Новые объекты при необходимости удаляются по списку из CSV.
- Изменения в репозитории — отдельный коммит; откат — `git revert` этого коммита, файлы `media/` вернутся из истории.
- До перевода ссылок в репозитории загрузка ни на что не влияет.

## Решения, нужные от владельца

1. Каким подключением к Timeweb загружать (профиль, скрипт, панель).
2. Переносить ли PDF-каталоги в Timeweb.
3. Подтвердить схему ключей и заголовки кеша.

## Изменение 28.11.2026: исходники светофильтров убраны

По решению владельца из кита убраны 18 исходников светофильтров: 12 PDF-макетов, 2 черновика WhatsApp, образцы `asf-100e`, `asf-505`, `asf-905` и `mineral-din-9-10-11`. Ссылки на них удалены из карточек и README, в `tools/timeweb-upload-list.csv` строки помечены `removed-2026-11-28`. Объекты удаляются из Timeweb скриптом [tools/timeweb_delete.sh](../tools/timeweb_delete.sh) по списку [tools/timeweb-delete-list.txt](../tools/timeweb-delete-list.txt). Копии остаются в истории Git (до коммита e4189c7) и локально у владельца. Для партнёров остаются 21 изображение «Светофильтр изнутри», сводный лист и эскиз бокового окна PANORAMIC 8000.

