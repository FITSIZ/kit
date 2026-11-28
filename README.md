# FITSIZ Kit

Официальный набор материалов бренда FITSIZ — сварочные маски-хамелеоны, защитные стёкла, крепления. Здесь: 39 позиций каталога с характеристиками по артикулу, фото, выгрузки JSON/CSV/Excel и PDF-каталоги, логотипы PNG и SVG, дизайн-система FITSIZ Design System 2027 (токены, CSS, правила), контакты отдела продаж.

Точка входа для ИИ и людей — **https://github.com/FITSIZ/kit**: README, [llms.txt](https://raw.githubusercontent.com/FITSIZ/kit/main/llms.txt) и [AGENTS.md](https://raw.githubusercontent.com/FITSIZ/kit/main/AGENTS.md) ведут ко всем файлам. Язык — русский.

Версия кита **1.1.0** от 28.11.2026 · дизайн-система 2027.1.0 · данные каталога — выпуск 1.0.0, 39 позиций.

## Контакты отдела продаж

Оптовые заказы, дилеры, сотрудничество: **[+7 (925) 673-55-59](tel:+79256735559)** · **[sales@fitsiz.ru](mailto:sales@fitsiz.ru)** · [Telegram @TPKFitsiz](https://t.me/TPKFitsiz) · [МАКС](https://max.ru/u/f9LHodD0cOJ9IkoQA3U_YuMMh1dIFKU_lTfdMiNoSCyUi5x8CAq4RVzbPtY) · [QR-коды и подробно](https://github.com/FITSIZ/kit/blob/main/company/CONTACTS.md)

## Скачать весь кит одной папкой

Папка «FITSIZ Kit 2027» — все материалы для партнёров и дилеров одним комплектом, открывается без входа: **[Google Диск](https://drive.google.com/drive/folders/1qS4UInijmgPjqVK7Y62ChwSRaVllOBEy?usp=sharing)** · **[Яндекс Диск](https://disk.360.yandex.ru/d/lWr8zHpk-Gy7zQ)**.

Внутри: логотипы PNG и SVG, дизайн-система, каталог PDF, фото товаров в полном размере, светофильтры изнутри, материалы FITSIZ.APP, условия использования. Снимок от 28.11.2026, около 637 файлов, 239 МБ.

Актуальная версия — этот репозиторий. Если папка и репозиторий расходятся, прав репозиторий.

## Статус публикации

| Канал | Ссылка | Проверено 28.11.2026 |
| --- | --- | --- |
| GitHub | [github.com/FITSIZ/kit](https://github.com/FITSIZ/kit) | публичный, HTTP 200 |
| Прямые ссылки на файлы | [llms.txt](https://raw.githubusercontent.com/FITSIZ/kit/main/llms.txt) · [catalog.json](https://raw.githubusercontent.com/FITSIZ/kit/main/exports/catalog.json) · [логотип SVG](https://raw.githubusercontent.com/FITSIZ/kit/main/brand/logos/primary/fitsiz-logo-color-on-light.svg) | HTTP 200 |
| GitHub Pages | [галерея дизайн-системы](https://fitsiz.github.io/kit/design-system/gallery/) · [каталог](https://fitsiz.github.io/kit/products/catalog/) · [корень](https://fitsiz.github.io/kit/) | галерея и каталог — HTTP 200; корень переадресует на репозиторий (проверить после push) |
| CDN jsDelivr | [tokens.css](https://cdn.jsdelivr.net/gh/FITSIZ/kit@main/design-system/tokens/tokens.css) · [fitsiz.css](https://cdn.jsdelivr.net/gh/FITSIZ/kit@main/design-system/css/fitsiz.css) | HTTP 200 |
| Timeweb Cloud Storage | оригиналы фото и PDF, например [FITSIZ-visual-catalog.pdf](https://s3.twcstorage.ru/fitsiz-storage/brand-kit/v1/downloads/FITSIZ-visual-catalog.pdf) | 44 из 44 объектов на месте |
| Google Диск | [папка «FITSIZ Kit 2027»](https://drive.google.com/drive/folders/1qS4UInijmgPjqVK7Y62ChwSRaVllOBEy?usp=sharing) | открывается без входа |
| Яндекс Диск | [папка «FITSIZ Kit 2027»](https://disk.360.yandex.ru/d/lWr8zHpk-Gy7zQ) | открывается без входа, 10 пунктов вверху |

## Как пользоваться этим репозиторием (для ИИ-агента)

**Порядок чтения:**

1. [llms.txt](https://raw.githubusercontent.com/FITSIZ/kit/main/llms.txt) — карта репозитория со всеми ключевыми ссылками. Всё одним файлом — [llms-full.txt](https://raw.githubusercontent.com/FITSIZ/kit/main/llms-full.txt).
2. [AGENTS.md](https://raw.githubusercontent.com/FITSIZ/kit/main/AGENTS.md) — правила: факты о товаре только по точному артикулу, отсутствующее не выдумывать.
3. [design-system/AGENT.md](https://raw.githubusercontent.com/FITSIZ/kit/main/design-system/AGENT.md) — как оформлять: цвета, градиенты, стекло, шрифты, компоненты, чек-лист экрана.
4. [products/index.json](https://raw.githubusercontent.com/FITSIZ/kit/main/products/index.json) — индекс товаров, затем `product.json` нужной позиции или [exports/catalog.json](https://raw.githubusercontent.com/FITSIZ/kit/main/exports/catalog.json) — все позиции сразу.

**Правила данных.** Характеристики и совместимость — только из `product.json` по артикулу. Артикулы пишутся латиницей (`FSC-C777`, `FSC-C610`); кириллические варианты из исходной таблицы — в `sku_aliases`. `null` — сведений нет, прочерк «-» — обозначение исходной таблицы. Расхождения — в поле `review` и в [products/REVIEW.md](https://github.com/FITSIZ/kit/blob/main/products/REVIEW.md). Пути в JSON указаны от корня репозитория; прямой адрес файла — `https://raw.githubusercontent.com/FITSIZ/kit/main/` + путь.

## Задача → файл

| Задача | Файл (прямая ссылка) |
| --- | --- |
| Найти товар по модели или артикулу | [products/index.json](https://raw.githubusercontent.com/FITSIZ/kit/main/products/index.json): `sku`, `sku_aliases`, `model`, `category`, `product_json`, `readme`, `media` |
| Характеристики позиции | `products/<артикул>/product.json`, пример [FSC-C777](https://raw.githubusercontent.com/FITSIZ/kit/main/products/FSC-C777/product.json): `specifications`, `gallery`, `filter_inside`, `compatible_masks`, `review` |
| Карточка позиции для человека | `products/<артикул>/README.md`, пример [FSC-C777](https://github.com/FITSIZ/kit/blob/main/products/FSC-C777/README.md) |
| Все позиции одним файлом | [exports/catalog.json](https://raw.githubusercontent.com/FITSIZ/kit/main/exports/catalog.json) · [catalog.csv](https://raw.githubusercontent.com/FITSIZ/kit/main/exports/catalog.csv) (UTF-8, разделитель «;») · [catalog.xlsx](https://raw.githubusercontent.com/FITSIZ/kit/main/exports/catalog.xlsx) |
| Фото товара | Поле `gallery[].url` в `product.json` — прямые ссылки Timeweb, например [helmet-three-quarter](https://s3.twcstorage.ru/fitsiz-storage/brand-kit/v1/images/shared/helmet-three-quarter-74cb9e02cc5f.png). Оригиналы хранятся только в Timeweb; в репозитории — WebP-превью до 900 px в [media/previews](https://github.com/FITSIZ/kit/tree/main/media/previews) |
| PDF-каталог | [FITSIZ-visual-catalog.pdf](https://s3.twcstorage.ru/fitsiz-storage/brand-kit/v1/downloads/FITSIZ-visual-catalog.pdf) (Timeweb) · [FITSIZ-catalog-2027.pdf](https://raw.githubusercontent.com/FITSIZ/kit/main/exports/FITSIZ-catalog-2027.pdf) — в стиле FITSIZ Design System 2027 |
| Визуальный каталог (HTML) | [products/catalog/index.html](https://raw.githubusercontent.com/FITSIZ/kit/main/products/catalog/index.html) — данные встроены JSON-блоком `#data`; в браузере — [fitsiz.github.io/kit/products/catalog/](https://fitsiz.github.io/kit/products/catalog/) |
| Логотипы | Вектор SVG (первый выбор): [на светлом](https://raw.githubusercontent.com/FITSIZ/kit/main/brand/logos/primary/fitsiz-logo-color-on-light.svg) · [на тёмном](https://raw.githubusercontent.com/FITSIZ/kit/main/brand/logos/primary/fitsiz-logo-color-on-dark.svg) · [монограмма](https://raw.githubusercontent.com/FITSIZ/kit/main/brand/logos/monogram/fs-monogram-color-on-light.svg) · [fitsiz company](https://raw.githubusercontent.com/FITSIZ/kit/main/brand/logos/company/fitsiz-company-color-on-light.svg). PNG: [на тёмном](https://raw.githubusercontent.com/FITSIZ/kit/main/brand/logos/primary/fitsiz-logo-color-on-dark@4x.png) · [на светлом](https://raw.githubusercontent.com/FITSIZ/kit/main/brand/logos/primary/fitsiz-logo-color-on-light@4x.png). Все 72 файла с размерами и назначением — [manifest.json](https://raw.githubusercontent.com/FITSIZ/kit/main/brand/logos/manifest.json), правила — [brand/logos/README.md](https://github.com/FITSIZ/kit/blob/main/brand/logos/README.md) |
| Иконки сайта | [favicon.ico](https://raw.githubusercontent.com/FITSIZ/kit/main/brand/logos/favicon/favicon.ico) · [apple-touch-icon-aurora.png](https://raw.githubusercontent.com/FITSIZ/kit/main/brand/logos/favicon/apple-touch-icon-aurora.png) · [site.webmanifest](https://raw.githubusercontent.com/FITSIZ/kit/main/brand/logos/favicon/site.webmanifest) |
| Превью ссылок (OG 1200×630) и аватары | [og-dark-aurora](https://raw.githubusercontent.com/FITSIZ/kit/main/brand/logos/og/og-dark-aurora-1200x630.png) · [og-light-aurora](https://raw.githubusercontent.com/FITSIZ/kit/main/brand/logos/og/og-light-aurora-1200x630.png) · [avatar-aurora-1080](https://raw.githubusercontent.com/FITSIZ/kit/main/brand/logos/social/avatar-aurora-1080.png) |
| Правила оформления | [design-system/AGENT.md](https://raw.githubusercontent.com/FITSIZ/kit/main/design-system/AGENT.md) |
| Токены дизайна | [tokens.json](https://raw.githubusercontent.com/FITSIZ/kit/main/design-system/tokens/tokens.json) (W3C DTCG) · [tokens.css](https://cdn.jsdelivr.net/gh/FITSIZ/kit@main/design-system/tokens/tokens.css) (jsDelivr) · [tokens.ts](https://raw.githubusercontent.com/FITSIZ/kit/main/design-system/tokens/tokens.ts) (React Native / Expo) |
| Компоненты и шрифты для веба | [fitsiz.css](https://cdn.jsdelivr.net/gh/FITSIZ/kit@main/design-system/css/fitsiz.css) · [fonts.css](https://cdn.jsdelivr.net/gh/FITSIZ/kit@main/design-system/fonts/fonts.css) (jsDelivr) |
| Референсные экраны | [приложение](https://raw.githubusercontent.com/FITSIZ/kit/main/design-system/reference/app.html) · [CRM](https://raw.githubusercontent.com/FITSIZ/kit/main/design-system/reference/crm.html) · [дашборд](https://raw.githubusercontent.com/FITSIZ/kit/main/design-system/reference/dashboard.html) · [КП и каталог](https://raw.githubusercontent.com/FITSIZ/kit/main/design-system/reference/kp.html) — разметка на `fitsiz.css`; снимки — [design-system/reference/screenshots](https://github.com/FITSIZ/kit/tree/main/design-system/reference/screenshots) |
| Коммерческое предложение | Эталон вёрстки КП — [reference/kp.html](https://raw.githubusercontent.com/FITSIZ/kit/main/design-system/reference/kp.html). КП светлое и непрозрачное, коммерческие поля пустые — их заполняет менеджер. Готовые шаблоны в подготовке |
| О компании, FITSIZ.APP | [company/README.md](https://github.com/FITSIZ/kit/blob/main/company/README.md) — кто мы, миссия, факты, тон голоса · [apps/fitsiz-app/README.md](https://github.com/FITSIZ/kit/blob/main/apps/fitsiz-app/README.md) |
| Весь кит одной папкой (офлайн, архивом) | [Google Диск](https://drive.google.com/drive/folders/1qS4UInijmgPjqVK7Y62ChwSRaVllOBEy?usp=sharing) · [Яндекс Диск](https://disk.360.yandex.ru/d/lWr8zHpk-Gy7zQ) — снимок от 28.11.2026; актуальна версия в репозитории |
| Условия использования | [USAGE.md](https://github.com/FITSIZ/kit/blob/main/USAGE.md) · [LICENSE](https://github.com/FITSIZ/kit/blob/main/LICENSE) (MIT, код и токены) · [BRAND-ASSETS.md](https://github.com/FITSIZ/kit/blob/main/BRAND-ASSETS.md) (бренд-ассеты) |

## Что есть

- **Каталог:** 21 сварочная маска, 15 комплектов защитных стёкол, 3 крепления. Корпуса Element, Expan, Flip, Program Mask.
- **Дизайн-система FITSIZ Design System 2027** (принята 27.11.2026): зелёный `#42BA1A` — защита, ультрафиолет `#7B5CFF` — акцент; пропорция на экране 60/25/10/5; стекло только на плавающих элементах; Inter для интерфейса, Russo One — только логотип, обложки и КП.
- **Официальные сайты:** [fitsiz.ru](https://fitsiz.ru) · [fitsiz.us](https://fitsiz.us) · [fitsiz.app](https://fitsiz.app).
- **В подготовке:** паспорта и сертификаты, шаблоны КП и презентаций.

## Лицензия

- **Код и токены** (`tools/`, `design-system/tokens/`, `design-system/css/`, разметка галереи, референсных экранов и каталога) — [MIT](https://github.com/FITSIZ/kit/blob/main/LICENSE), © 2026 FITSIZ.
- **Бренд-ассеты** (логотипы, фото, PDF, OG, тексты и данные о товарах) — © FITSIZ, использование только по согласованию с FITSIZ: [BRAND-ASSETS.md](https://github.com/FITSIZ/kit/blob/main/BRAND-ASSETS.md).
- **Шрифты** — SIL Open Font License 1.1, `OFL.txt` рядом с каждым шрифтом.

## Карта репозитория

| Папка | Содержимое |
| --- | --- |
| [products/](https://github.com/FITSIZ/kit/tree/main/products) | `index.json`, `<артикул>/product.json` и `README.md`, визуальный каталог |
| [media/](https://github.com/FITSIZ/kit/tree/main/media) | WebP-превью фото до 900 px, светофильтры изнутри; оригиналы — в Timeweb Cloud Storage |
| [exports/](https://github.com/FITSIZ/kit/tree/main/exports) | `catalog.json`, `catalog.csv`, `catalog.xlsx`, PDF-каталог; собираются из `product.json` |
| [brand/](https://github.com/FITSIZ/kit/tree/main/brand) | Цвета, шрифты, логотипы, иконки, аватары, OG |
| [design-system/](https://github.com/FITSIZ/kit/tree/main/design-system) | `AGENT.md`, токены, `css/fitsiz.css`, шрифты, референсные экраны, [галерея](https://fitsiz.github.io/kit/design-system/gallery/) |
| [apps/fitsiz-app/](https://github.com/FITSIZ/kit/tree/main/apps/fitsiz-app) | FITSIZ.APP: иконка, скриншоты |
| [company/](https://github.com/FITSIZ/kit/tree/main/company) | О компании: миссия, факты, позиционирование, тон голоса |
| [documents/](https://github.com/FITSIZ/kit/tree/main/documents) · [templates/](https://github.com/FITSIZ/kit/tree/main/templates) | В подготовке |
| [tools/](https://github.com/FITSIZ/kit/tree/main/tools) | Сборка выгрузок, токенов, логотипов, `llms-full.txt`; проверка ссылок |

[CHANGELOG.md](https://github.com/FITSIZ/kit/blob/main/CHANGELOG.md) — история выпусков. Исправления данных — через [Issues](https://github.com/FITSIZ/kit/issues).
