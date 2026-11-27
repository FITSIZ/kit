<p><img src="brand/logos/og/og-dark-aurora-1200x630.png" alt="FITSIZ — видишь лучше, варишь точнее" width="100%"></p>

# FITSIZ Kit

Официальные материалы FITSIZ для партнёров, авторов и разработчиков. FITSIZ — бренд сварочных масок-хамелеонов, защитных стёкол и креплений. Здесь характеристики по артикулу, фотографии, каталог, логотипы и дизайн-система **FITSIZ Design System 2027**.

**[Найти товар](products/README.md)** · **[Скачать каталог (PDF)](https://s3.twcstorage.ru/fitsiz-storage/brand-kit/v1/downloads/FITSIZ-visual-catalog.pdf)** · **[Взять логотип](brand/logos/README.md)** · **[Подключить дизайн-систему](design-system/README.md)** · **[Собрать КП](templates/README.md)** · **[FITSIZ.APP](apps/fitsiz-app/README.md)**

Сайт [fitsiz.ru](https://fitsiz.ru) · [История изменений](CHANGELOG.md) · [Правила использования](USAGE.md) · Для ИИ-агентов: [llms.txt](llms.txt), [AGENTS.md](AGENTS.md), [design-system/AGENT.md](design-system/AGENT.md)

## Что можно взять

| Задача | Где | Состояние |
| --- | --- | --- |
| Найти товар по модели или артикулу | [Каталог продукции](products/README.md), [визуальный каталог](products/index.html) | Готово: 21 маска, 15 комплектов стёкол, 3 крепления |
| Скачать каталог одним файлом | [PDF в Timeweb](https://s3.twcstorage.ru/fitsiz-storage/brand-kit/v1/downloads/FITSIZ-visual-catalog.pdf), [копия в репозитории](exports/FITSIZ-visual-catalog.pdf) | Готово |
| Скачать фото товара | [Фотографии по артикулу](media/README.md) | Готово, оригиналы PNG |
| Импортировать данные в сайт | [JSON](exports/catalog.json), [CSV](exports/catalog.csv), [Excel](exports/catalog.xlsx), [индекс по артикулу](products/index.json) | Готово, [описание выгрузок](exports/README.md) |
| Взять логотип, иконку сайта, аватар, обложку ссылки | [Логотипы под задачи](brand/logos/README.md) | Готово, растр; векторные мастера в подготовке |
| Оформить сайт, приложение, CRM, дашборд | [FITSIZ Design System 2027](design-system/README.md), [галерея](design-system/gallery/index.html), [референсные экраны](design-system/reference/README.md) | Принята 27.11.2026 |
| Собрать КП, презентацию, пост | [Шаблоны](templates/README.md), [референс КП](design-system/reference/kp.html) | Шаблоны в подготовке |
| Паспорта, инструкции, сертификаты | [Документы](documents/README.md) | В подготовке |
| О компании, описания и контакты | [Компания](company/README.md) | В подготовке |

## FITSIZ Design System 2027

Зелёный — цвет защиты, ультрафиолет `#7B5CFF` — то, от чего защищаем. Графитовый спокойный интерфейс, тонкие линии, Inter обычного регистра, живое стекло на плавающих элементах, медленные переливы только в точках внимания.

<p><img src="design-system/reference/screenshots/app-dark.png" alt="FITSIZ.APP в FITSIZ Design System 2027" width="100%"></p>

- **[Открыть галерею онлайн](https://fitsiz.github.io/kit/design-system/gallery/)** · [исходник](design-system/gallery/index.html) — вся система на одной странице: бренд, цвет, градиенты, стекло, движение, шрифт, форма, компоненты.
- Референсные экраны онлайн: [приложение](https://fitsiz.github.io/kit/design-system/reference/app.html) · [CRM](https://fitsiz.github.io/kit/design-system/reference/crm.html) · [дашборд](https://fitsiz.github.io/kit/design-system/reference/dashboard.html) · [КП и каталог](https://fitsiz.github.io/kit/design-system/reference/kp.html).
- [Токены](design-system/tokens/tokens.json) в формате W3C Design Tokens → [CSS](design-system/tokens/tokens.css) и [React Native](design-system/tokens/tokens.ts).
- [Классы](design-system/css/fitsiz.css): кнопки, поля, переключатели, метки, стекло, аврора, переливы.
- [Описание для ИИ-агентов](design-system/AGENT.md): когда что применять, правильно и неправильно, чек-лист приёмки экрана.
- [Шрифты](design-system/fonts/README.md): Russo One, Inter, JetBrains Mono, SIL OFL 1.1.

## FITSIZ.APP

Приложение FITSIZ для сварщиков: подключение маски и настройка затемнения с телефона. [Раздел приложения](apps/fitsiz-app/README.md): иконка и скриншоты; [референс экранов](design-system/reference/app.html) в новой дизайн-системе. Описание функций и сведения о выпущенной версии в подготовке. Сайт приложения [fitsiz.app](https://fitsiz.app).

## Как найти позицию по артикулу

1. Откройте [индекс](products/index.json) и найдите позицию по `sku`, `sku_aliases` или `model`. Основное написание артикулов латинское. Для FSC-C777 и FSC-C610 в `sku_aliases` указан вариант с кириллической «С» из исходной таблицы.
2. Поле `product_json` ведёт к данным позиции, `readme` — к карточке, `media` — к папке изображений. Пути указаны от корня репозитория.
3. Характеристики — в `specifications`. Изображения в массиве `gallery` идут в порядке показа, у каждого есть подпись `label`, тип вида `view` и прямой публичный `url`. Данные о внутренней стороне светофильтра маски — в `filter_inside`.
4. Примечания и расхождения источников — в `review` и `unconfirmed_fields`. Значение `null` означает отсутствие сведений, прочерк сохраняет обозначение исходной таблицы. Совместимость расходников — в `compatible_masks`.

Все изображения и PDF доступны по HTTPS без авторизации.

## Карта репозитория

| Папка | Содержимое |
| --- | --- |
| [products/](products/README.md) | Карточка и `product.json` по артикулу, индекс, визуальный каталог |
| [media/](media/README.md) | Фотографии и иллюстрации по артикулу, макеты светофильтров |
| [exports/](exports/README.md) | Сводные JSON, CSV, Excel и PDF-каталог с версией и датой |
| [brand/](brand/README.md) | Цвета, шрифты и [логотипы под задачи](brand/logos/README.md) |
| [design-system/](design-system/README.md) | FITSIZ Design System 2027: токены, классы, шрифты, галерея, референсы, описание для агентов |
| [apps/fitsiz-app/](apps/fitsiz-app/README.md) | FITSIZ.APP |
| [company/](company/README.md) | О компании |
| [documents/](documents/README.md) | Паспорта, инструкции, сертификаты |
| [templates/](templates/README.md) | КП, презентации, посты |
| [tools/](tools/) | Сборка выгрузок, токенов, логотипов и проверка ссылок |

Исправления и вопросы по данным — через [Issues](https://github.com/Fitsiz/kit/issues).
