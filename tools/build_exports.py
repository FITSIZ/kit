#!/usr/bin/env python3
"""Сборка выгрузок каталога из products/<SKU>/product.json.

Источник фактов — product.json по артикулу. Выгрузки в exports/ только
пересобираются этим скриптом, вручную их не правят.

    python3 tools/build_exports.py           # собрать
    python3 tools/build_exports.py --check   # сверить JSON, CSV и XLSX

Нужен openpyxl (pip install openpyxl).
"""
import csv
import datetime
import glob
import io
import json
import os
import sys

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font

RELEASE_VERSION = "1.0.0"
RELEASE_DATE = "2026-11-27"
SCHEMA_VERSION = 1

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "exports")
SEP = "; "

BASE_COLUMNS = [
    ("sku", "Артикул"),
    ("sku_aliases", "Другие написания артикула"),
    ("model", "Модель"),
    ("category", "Категория"),
    ("description", "Описание"),
    ("compatible_masks", "Совместимые маски"),
    ("cover_url", "Главное изображение"),
    ("gallery_urls", "Все изображения"),
    ("readme", "Карточка"),
    ("product_json", "Данные позиции"),
    ("review", "Примечания и расхождения"),
]


def load_products():
    index = json.load(open(os.path.join(ROOT, "products", "index.json"), encoding="utf-8"))
    order = [p["product_json"] for p in index["products"]]
    found = sorted(os.path.relpath(f, ROOT) for f in glob.glob(os.path.join(ROOT, "products", "*", "product.json")))
    if sorted(order) != found:
        sys.exit("index.json и папки products/ расходятся")
    products = [json.load(open(os.path.join(ROOT, f), encoding="utf-8")) for f in order]
    skus = [p["sku"] for p in products]
    if len(set(skus)) != len(skus):
        sys.exit("Повторяющийся артикул")
    return index, products


def spec_keys(products):
    keys = []
    for p in products:
        for k in p["specifications"]:
            if k not in keys:
                keys.append(k)
    return keys


def row_for(p, index_entry, keys):
    gallery = sorted(p.get("gallery") or [], key=lambda g: g.get("position", 0))
    review = list(p.get("review") or [])
    if p.get("data_availability_note"):
        review.append(p["data_availability_note"])
    base = {
        "sku": p["sku"],
        "sku_aliases": SEP.join(p.get("sku_aliases") or []),
        "model": p["model"],
        "category": p["category"],
        "description": p.get("description") or "",
        "compatible_masks": SEP.join(m["sku"] for m in (p.get("compatible_masks") or [])),
        "cover_url": index_entry.get("cover_url") or (gallery[0]["url"] if gallery else ""),
        "gallery_urls": SEP.join(g["url"] for g in gallery),
        "readme": index_entry["readme"],
        "product_json": index_entry["product_json"],
        "review": " ".join(review),
    }
    row = [base[k] for k, _ in BASE_COLUMNS]
    row += ["" if p["specifications"].get(k) is None else str(p["specifications"][k]) for k in keys]
    return row


def build():
    index, products = load_products()
    keys = spec_keys(products)
    header = [title for _, title in BASE_COLUMNS] + keys
    by_sku = {e["sku"]: e for e in index["products"]}
    rows = [row_for(p, by_sku[p["sku"]], keys) for p in products]

    meta = {
        "brand": "FITSIZ",
        "release_version": RELEASE_VERSION,
        "release_date": RELEASE_DATE,
        "schema_version": SCHEMA_VERSION,
        "product_count": len(products),
        "source": "products/<SKU>/product.json",
        "path_base": "Корень репозитория github.com/FITSIZ/kit",
        "pdf_url": index.get("pdf_url"),
    }
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "catalog.json"), "w", encoding="utf-8") as f:
        json.dump({**meta, "products": products}, f, ensure_ascii=False, indent=2)
        f.write("\n")

    with open(os.path.join(OUT, "catalog.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";", quoting=csv.QUOTE_MINIMAL)
        w.writerow(header)
        w.writerows(rows)

    wb = Workbook()
    ws = wb.active
    ws.title = "Каталог"
    ws.append(header)
    for r in rows:
        ws.append(r)
    for c in ws[1]:
        c.font = Font(bold=True)
    for row in ws.iter_rows():
        for c in row:
            c.number_format = "@"  # текст: значения совпадают с CSV
    ws.freeze_panes = "B2"
    info = wb.create_sheet("Выпуск")
    for k, v in meta.items():
        info.append([k, "" if v is None else str(v)])
    stamp = datetime.datetime.fromisoformat(RELEASE_DATE + "T00:00:00")
    wb.properties.created = wb.properties.modified = stamp
    wb.properties.creator = "FITSIZ"
    wb.save(os.path.join(OUT, "catalog.xlsx"))
    print(f"exports/: {len(products)} позиций, {len(header)} столбцов, выпуск {RELEASE_VERSION} от {RELEASE_DATE}")


def check():
    index, products = load_products()
    keys = spec_keys(products)
    by_sku = {e["sku"]: e for e in index["products"]}
    expected = [[t for _, t in BASE_COLUMNS] + keys] + [row_for(p, by_sku[p["sku"]], keys) for p in products]
    with open(os.path.join(OUT, "catalog.csv"), encoding="utf-8-sig", newline="") as f:
        csv_rows = list(csv.reader(f, delimiter=";"))
    ws = load_workbook(os.path.join(OUT, "catalog.xlsx"), read_only=True)["Каталог"]
    xlsx_rows = [["" if v is None else str(v) for v in r] for r in ws.iter_rows(values_only=True)]
    data = json.load(open(os.path.join(OUT, "catalog.json"), encoding="utf-8"))
    ok = csv_rows == expected and xlsx_rows == expected and data["products"] == products
    print("Выгрузки совпадают с product.json" if ok else "РАСХОЖДЕНИЕ в выгрузках")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    check() if "--check" in sys.argv else build()
