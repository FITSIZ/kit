# FITSIZ Kit

Официальные материалы FITSIZ для партнёров, авторов и разработчиков. FITSIZ — бренд сварочных масок, защитных стёкол и креплений. Здесь собраны характеристики по артикулу, фотографии, каталог, бренд и дизайн-система.

**[Найти товар](products/README.md)** · **[Скачать каталог (PDF)](https://s3.twcstorage.ru/fitsiz-storage/brand-kit/v1/downloads/FITSIZ-visual-catalog.pdf)** · **[Скачать фото](media/README.md)** · **[Взять логотип](brand/logos/README.md)** · **[Подключить дизайн-систему](design-system/README.md)** · **[Собрать КП](templates/README.md)**

Выпуск 1.0.0 от 27 ноября 2026 г. · [История изменений](CHANGELOG.md) · [Правила использования](USAGE.md) · Сайт [fitsiz.ru](https://fitsiz.ru)

## Что можно взять

| Задача | Где | Состояние |
| --- | --- | --- |
| Найти товар по модели или артикулу | [Каталог продукции](products/README.md), [визуальный каталог](products/index.html) | Готово: 21 маска, 15 комплектов стёкол, 3 крепления |
| Скачать каталог одним файлом | [PDF в Timeweb](https://s3.twcstorage.ru/fitsiz-storage/brand-kit/v1/downloads/FITSIZ-visual-catalog.pdf), [копия в репозитории](exports/FITSIZ-visual-catalog.pdf) | Готово |
| Скачать фото товара | [Фотографии по артикулу](media/README.md) | Готово, оригиналы PNG |
| Импортировать данные в сайт | [JSON](exports/catalog.json), [CSV](exports/catalog.csv), [Excel](exports/catalog.xlsx), [индекс по артикулу](products/index.json) | Готово, [описание выгрузок](exports/README.md) |
| Взять логотип | [Логотипы под задачи](brand/logos/README.md): сайт, иконка, соцсети, превью ссылок | Готово, растр; векторные мастера в подготовке |
| Подключить дизайн-систему | [Дизайн-система](design-system/README.md), [описание для ИИ-агентов](design-system/AGENT.md) | v1 доступна, 2.0 — черновик на согласовании |
| Собрать КП, презентацию, пост | [Шаблоны](templates/README.md) | В подготовке |
| Паспорта, инструкции, сертификаты | [Документы](documents/README.md) | В подготовке |
| О компании, описания и контакты | [Компания](company/README.md) | В подготовке |

## FITSIZ.APP

Приложение FITSIZ для сварщиков. [Раздел приложения](apps/fitsiz-app/README.md): иконка и скриншоты интерфейса. Описание функций и сведения о выпущенной версии в подготовке. Сайт приложения [fitsiz.app](https://fitsiz.app).

## Как найти позицию по артикулу

1. Откройте [индекс](products/index.json) и найдите позицию по `sku`, `sku_aliases` или `model`. Основное написание артикулов латинское. Для FSC-C777 и FSC-C610 в `sku_aliases` указан вариант с кириллической «С» из исходной таблицы.
2. Поле `product_json` ведёт к данным позиции, `readme` — к карточке, `media` — к папке изображений. Пути указаны от корня репозитория.
3. Характеристики — в `specifications`. Изображения в массиве `gallery` идут в порядке показа, у каждого есть подпись `label`, тип вида `view` и прямой публичный `url`. Данные о внутренней стороне светофильтра маски — в `filter_inside`.
4. Примечания и расхождения источников — в `review` и `unconfirmed_fields`. Значение `null` означает отсутствие сведений, прочерк сохраняет обозначение исходной таблицы. Совместимость расходников — в `compatible_masks`.

Все изображения и PDF доступны по HTTPS без авторизации.

## Структура

| Папка | Содержимое |
| --- | --- |
| [products/](products/README.md) | Карточка и `product.json` по артикулу, индекс, визуальный каталог |
| [media/](media/README.md) | Фотографии и иллюстрации по артикулу, макеты светофильтров |
| [exports/](exports/README.md) | Сводные JSON, CSV, Excel и PDF-каталог с версией и датой |
| [brand/](brand/README.md) | Логотипы, цвета, шрифты |
| [design-system/](design-system/README.md) | Токены, стили и компоненты |
| [apps/fitsiz-app/](apps/fitsiz-app/README.md) | FITSIZ.APP |
| [company/](company/README.md) | О компании |
| [documents/](documents/README.md) | Паспорта, инструкции, сертификаты |
| [templates/](templates/README.md) | КП, презентации, посты |
| [tools/](tools/) | Скрипты сборки выгрузок и проверки ссылок |

Правила для ИИ-агентов — в [AGENTS.md](AGENTS.md), описание дизайн-системы для агентов — в [design-system/AGENT.md](design-system/AGENT.md). Исправления и вопросы по данным — через [Issues](https://github.com/Fitsiz/kit/issues).
