#!/usr/bin/env python3
"""llms-full.txt: ключевые тексты FITSIZ Kit одним файлом для нейросетей.

Склеивает README.md, AGENTS.md, design-system/AGENT.md, brand/logos/README.md, USAGE.md
и сводку каталога из exports/catalog.json (без пересказа: значения как в product.json).

    python3 tools/build_llms.py
    python3 tools/build_llms.py --check
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "llms-full.txt")
RAW = "https://raw.githubusercontent.com/FITSIZ/kit/main/"
DOCS = ["README.md", "company/README.md", "AGENTS.md", "design-system/AGENT.md", "brand/logos/README.md", "USAGE.md", "BRAND-ASSETS.md", "company/CONTACTS.md"]
KEY_SPECS = ["Размер смотрового окна", "Степени затемнения", "Количество сенсоров", "Подходящие виды сварки",
             "Тип питания АСФ", "Корпус", "Модель оголовья", "Наружное защитное стекло, артикул",
             "Внутреннее защитное стекло, артикул", "Размер, мм", "Количество, шт.", "Штрихкод EAN-13", "Гарантия"]


def catalog_summary():
    data = json.load(open(os.path.join(ROOT, "exports", "catalog.json"), encoding="utf-8"))
    idx = {p["sku"]: p for p in json.load(open(os.path.join(ROOT, "products", "index.json"), encoding="utf-8"))["products"]}
    lines = [f"# Сводка каталога FITSIZ (exports/catalog.json, выпуск {data['release_version']} от {data['release_date']})", "",
             f"Позиций: {data['product_count']}. Полные данные позиции: {RAW}products/<артикул>/product.json. "
             "Значение «-» — обозначение исходной таблицы; отсутствующие поля не указаны.", ""]
    for p in data["products"]:
        e = idx[p["sku"]]
        lines.append(f"## {p['sku']} — {p['model']}")
        if p.get("sku_aliases"):
            lines.append(f"- Другие написания артикула: {', '.join(p['sku_aliases'])}")
        lines.append(f"- Категория: {p['category']}")
        if p.get("description"):
            lines.append(f"- Описание: {p['description']}")
        for k in KEY_SPECS:
            v = p["specifications"].get(k)
            if v not in (None, ""):
                lines.append(f"- {k}: {v}")
        if p.get("compatible_masks"):
            lines.append("- Совместимые маски: " + ", ".join(f"{m['sku']} ({m['model']})" for m in p["compatible_masks"]))
        for r in p.get("review") or []:
            lines.append(f"- Примечание: {r}")
        lines.append(f"- Данные: {RAW}{e['product_json']}")
        gal = sorted(p.get("gallery") or [], key=lambda g: g.get("position", 0))
        if gal:
            lines.append(f"- Фото ({len(gal)}): " + "; ".join(f"{g.get('label')}: {g['url']}" for g in gal[:3]) + (" …" if len(gal) > 3 else ""))
        lines.append("")
    return "\n".join(lines)


def build():
    parts = ["# FITSIZ Kit — полный текст для нейросетей",
             "",
             "> Склейка ключевых документов репозитория https://github.com/FITSIZ/kit и сводки каталога. "
             "Источник правды — исходные файлы; этот файл собирает tools/build_llms.py.",
             ""]
    for d in DOCS:
        text = open(os.path.join(ROOT, d), encoding="utf-8").read().strip()
        parts += ["", "=" * 80, f"Файл: {d} · {RAW}{d}", "=" * 80, "", text, ""]
    parts += ["", "=" * 80, "Сводка каталога · " + RAW + "exports/catalog.json", "=" * 80, "", catalog_summary()]
    return "\n".join(parts).rstrip() + "\n"


def main():
    text = build()
    if "--check" in sys.argv:
        ok = os.path.exists(OUT) and open(OUT, encoding="utf-8").read() == text
        print("llms-full.txt актуален" if ok else "Нужно пересобрать llms-full.txt")
        sys.exit(0 if ok else 1)
    open(OUT, "w", encoding="utf-8").write(text)
    print(f"llms-full.txt: {len(text) // 1024} КБ")


if __name__ == "__main__":
    main()
