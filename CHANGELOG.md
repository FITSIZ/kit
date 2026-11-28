# История изменений

## Не выпущено

## 1.1.0 — 28 ноября 2026 г.

Дизайн-система остаётся 2027.1.0, токены не менялись. Данные каталога — выпуск 1.0.0.

### Где опубликовано и проверено 28.11.2026

- GitHub: https://github.com/FITSIZ/kit — публичный, HTTP 200; ветка `main`.
- Прямые ссылки на файлы (raw.githubusercontent.com): `llms.txt`, `exports/catalog.json`, `exports/FITSIZ-catalog-2027.pdf`, `company/CONTACTS.md`, SVG-логотип — HTTP 200.
- GitHub Pages: [галерея дизайн-системы](https://fitsiz.github.io/kit/design-system/gallery/) и [каталог](https://fitsiz.github.io/kit/products/catalog/) — HTTP 200. Корень https://fitsiz.github.io/kit/ переадресует на репозиторий (`index.html`), проверено 28.11.2026.
- CDN jsDelivr: [tokens.css](https://cdn.jsdelivr.net/gh/FITSIZ/kit@main/design-system/tokens/tokens.css), [fitsiz.css](https://cdn.jsdelivr.net/gh/FITSIZ/kit@main/design-system/css/fitsiz.css), [логотип SVG](https://cdn.jsdelivr.net/gh/FITSIZ/kit@main/brand/logos/primary/fitsiz-logo-color-on-light.svg) — HTTP 200.
- Timeweb Cloud Storage (оригиналы фото и PDF): `tools/check_timeweb_upload.py` — 44 из 44 объектов на месте; 18 удалённых исходников светофильтров отвечают 403/404; [helmet-adapter.png](https://s3.twcstorage.ru/fitsiz-storage/brand-kit/v1/images/fsc-h1/helmet-adapter.png) (FSC-H1) — 200; [FITSIZ-visual-catalog.pdf](https://s3.twcstorage.ru/fitsiz-storage/brand-kit/v1/downloads/FITSIZ-visual-catalog.pdf) — 200.
- Google Диск: [папка «FITSIZ Kit 2027»](https://drive.google.com/drive/folders/1qS4UInijmgPjqVK7Y62ChwSRaVllOBEy?usp=sharing) — доступ по ссылке без входа, HTTP 200.
- Яндекс Диск: [папка «FITSIZ Kit 2027»](https://disk.360.yandex.ru/d/lWr8zHpk-Gy7zQ) — HTTP 200; публичный API отдаёт папку «FITSIZ Kit 2027», 10 пунктов на верхнем уровне.
- SVG-логотипы: 12 файлов в `brand/logos/`, `tools/build_brand_assets.py --check` — 72 файла, 0 ошибок.
- Контакты отдела продаж: [company/CONTACTS.md](company/CONTACTS.md) — HTTP 200.
- Лицензии: [LICENSE](LICENSE) (MIT, код и токены), [BRAND-ASSETS.md](BRAND-ASSETS.md) (© FITSIZ), шрифты — SIL OFL 1.1.
- Проверки репозитория: `check_links.py` — 1120 ссылок, 0 битых; `build_exports.py --check`, `build_tokens.py --check`, `build_llms.py --check` — совпадают.

### Изменения

- `index.html` в корне: переадресация https://fitsiz.github.io/kit/ на https://github.com/FITSIZ/kit (meta refresh, canonical, noindex).
- Ссылки на весь кит одной папкой «FITSIZ Kit 2027» (снимок от 28.11.2026, около 637 файлов, 239 МБ): Google Диск и Яндекс Диск — в README, llms.txt, AGENTS.md, USAGE.md, BRAND-ASSETS.md, exports/README.md. Актуальная версия — репозиторий.
- Контакты отдела продаж: `company/CONTACTS.md` (телефон, почта, Telegram, МАКС, QR-коды с сайта и проверенные QR для печати), блок в README, правило для ИИ-агентов в AGENTS.md, подвал каталога.
- Векторные логотипы SVG: основной знак, «fitsiz company», монограмма FS — по 4 варианта (для светлого и тёмного фона, одноцветные чёрный и белый). Обводка растровых мастеров, цвета брендбука #121212 и #42BA1A, IoU ≥ 0,997.
- Из кита убраны 18 исходников светофильтров (12 PDF-макетов, черновики, образцы поставщика); для партнёров остаются 21 изображение «Светофильтр изнутри», сводный лист и эскиз PANORAMIC 8000. Удаление объектов в Timeweb — `tools/timeweb_delete.sh`.
- Оригиналы фото и макетов перенесены в Timeweb Cloud Storage (62 файла догружены, проверка 62/62). В репозитории — WebP-превью до 900 px в `media/previews/`, ссылки в карточках и README ведут в Timeweb. Рабочая копия — около 30 МБ вместо 230.
- Лицензия: MIT для кода и токенов (`LICENSE`, © 2026 FITSIZ); бренд-ассеты — © FITSIZ, только по согласованию (`BRAND-ASSETS.md`); шрифты — SIL OFL 1.1.
- Облегчение репозитория: одинаковые фотографии (35 групп, 192 файла) хранятся один раз в `media/shared/` с именем `<вид>-<SHA-256[:12]>.png`, как в Timeweb. Пути в `product.json`, карточках, выгрузках и `llms-full.txt` обновлены, ссылки Timeweb не менялись. Рабочая копия — около 230 МБ вместо 533 МБ. У FSC-D010 нет своих файлов: `media` в индексе — `null`.
- Каталог в FITSIZ Design System 2027: `products/catalog/index.html` (поиск, фильтр по группам, страница позиции как КП, тёмная и светлая тема, мобильная версия) и `exports/FITSIZ-catalog-2027.pdf`. Собираются `tools/build_catalog.py` и `tools/render_catalog_pdf.mjs` из `product.json`; превью — WebP 896×640, оригиналы — ссылки Timeweb. Прежний `products/index.html` (11,5 МБ со встроенными картинками) удалён, ссылки из карточек ведут на `products/catalog/index.html#<артикул>`. `FITSIZ-visual-catalog.pdf` сохранён.

## 2027.1.0 — 27 ноября 2026 г. · FITSIZ Design System 2027

Принята владельцем 27.11.2026. Действующая система оформления всех продуктов FITSIZ.

- Палитра: пять цветов бренда — чёрный, белый, зелёный, лайм и новый ультрафиолет `#7B5CFF`; шкалы зелёного и ультрафиолета 50–950; статусы; пропорция 60/25/10/5.
- Шесть градиентов-токенов: аврора тёмная и светлая, protect, uv, weld, spectrum.
- Стекло трёх толщин, плотный режим, движение 140/220/600 мс и медленные переливы, радиусы 6–44 и круг.
- `design-system/tokens/tokens.json` (W3C DTCG) → `tokens.css`, `tokens.ts` скриптом `tools/build_tokens.py`.
- `design-system/css/fitsiz.css` — библиотека классов; `design-system/gallery/index.html` — живая галерея; `design-system/reference/` — экраны приложения, CRM, дашборда и КП с PNG.
- `design-system/AGENT.md` — описание для ИИ-агентов; `llms.txt` — карта репозитория для нейросетей.
- Шрифты Russo One, Inter 4.1 (300–700), JetBrains Mono 2.304 (400, 500) в woff2 и ttf с лицензиями SIL OFL 1.1.
- Логотипы под задачи в `brand/logos/`: основной (@1x/@2x/@4x), «fitsiz company», монограмма, favicon и манифест, аватары, превью ссылок; в новой палитре — обложки на авроре и ультрафиолете, аватары на авроре и ультрафиолете, крупные иконки на авроре.
- `USAGE.md`: условия для бренд-ассетов, кода и шрифтов разделены.

## История: дизайн-система v1

Предыдущая версия — `design-system/v1/` (четыре цвета, Russo One в заголовках, компоненты Button, Badge, Card). Не применяется в новых работах.

## 1.0.0 — 27 ноября 2026 г.

- Структура FITSIZ Kit: `products/`, `media/`, `exports/`, `brand/`, `design-system/`, `apps/fitsiz-app/`, `company/`, `documents/`, `templates/`.
- Каталог: 39 позиций (21 маска, 15 комплектов защитных стёкол, 3 крепления) перенесены в `products/<артикул>/`, изображения — в `media/products/<артикул>/`. Пути в `index.json` и `product.json` указаны от корня репозитория.
- Основное написание артикулов FSC-C777 и FSC-C610 — с латинской C. Кириллические варианты из исходной таблицы сохранены в `sku_aliases`.
- Выгрузки `exports/catalog.json`, `catalog.csv`, `catalog.xlsx` собираются скриптом `tools/build_exports.py` из `product.json`. Прежний `catalog.json` заменён этой выгрузкой.
- Ссылки на внутреннюю таблицу характеристик заменены текстом: таблица не публикуется.
- Бренд: логотипы PNG, цвета и шрифты. Дизайн-система v1.
- FITSIZ.APP: иконка и скриншоты интерфейса.

## 27 ноября 2026 г. — первая публикация

- Каталог продукции в папке `produkt/`.
