# Выгрузки каталога

Выпуск **1.0.0** от **27 ноября 2026 г.** · 39 позиций.

| Файл | Формат | Назначение |
| --- | --- | --- |
| [catalog.json](catalog.json) | JSON, UTF-8 | Все `product.json` одним файлом и сведения о выпуске: `release_version`, `release_date`, `schema_version` |
| [catalog.csv](catalog.csv) | CSV, UTF-8 с BOM, разделитель `;` | Одна строка на артикул: основные поля и все характеристики. Открывается в Excel |
| [catalog.xlsx](catalog.xlsx) | Excel | Те же строки и значения, что в CSV. Лист «Выпуск» — версия и дата |
| [FITSIZ-catalog-2027.pdf](FITSIZ-catalog-2027.pdf) | PDF, A4 альбомный | Каталог в FITSIZ Design System 2027: обложка с оглавлением и по одной позиции на страницу. Собирается из `product.json`: `python3 tools/build_catalog.py`, затем `node tools/render_catalog_pdf.mjs` |
| [FITSIZ-visual-catalog.pdf](FITSIZ-visual-catalog.pdf) | PDF | Визуальный каталог всех позиций. [Та же версия в Timeweb](https://s3.twcstorage.ru/fitsiz-storage/brand-kit/v1/downloads/FITSIZ-visual-catalog.pdf) |

Весь кит одной папкой: [Google Диск](https://drive.google.com/drive/folders/1qS4UInijmgPjqVK7Y62ChwSRaVllOBEy?usp=sharing) · [Яндекс Диск](https://disk.360.yandex.ru/d/lWr8zHpk-Gy7zQ) — снимок от 28.11.2026; актуальная версия — в репозитории.

Источник данных — `products/<артикул>/product.json`. Выгрузки не правят вручную. Исправление вносится в `product.json`, затем выгрузки пересобираются:

```bash
python3 tools/build_exports.py
python3 tools/build_exports.py --check
```

Проверка сверяет JSON, CSV и Excel построчно с `product.json`. Для сборки нужен пакет `openpyxl`.

Значения в CSV и Excel записаны текстом, как в исходной таблице. Прочерк означает «нет» или «не применяется» по обозначению таблицы. Пустая ячейка — сведений нет. Несколько значений в одной ячейке разделены `; `.
