#!/usr/bin/env python3
"""FITSIZ Design System 2027: сборка производных логотипов из растровых мастеров.

Мастера — PNG из дизайн-системы v1 (файлы *-original.png в brand/logos/*).
Знак не перерисовывается и не перекрашивается: только уменьшение (LANCZOS)
и размещение на холсте. Увеличение больше 2× запрещено.

    python3 tools/build_brand_assets.py           # собрать (Pillow)
    python3 tools/build_brand_assets.py --check   # проверить файлы и размеры

Обложки и аватары на авроре и ультрафиолете рисует tools/render_brand_assets.mjs
(браузер), этот скрипт только вносит их в manifest.json и проверяет.

Нужен Pillow.
"""
import json
import os
import re
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = os.path.join(ROOT, "brand", "logos")

DARK = (0x12, 0x12, 0x12, 255)
WHITE = (255, 255, 255, 255)
LIGHT_BG = (0xF3, 0xF5, 0xF2, 255)

MASTERS = {
    "logo_dark": "primary/fitsiz-logo-color-on-dark-original.png",
    "logo_light": "primary/fitsiz-logo-color-on-light-original.png",
    "logo_mono_white": "primary/fitsiz-logo-mono-white-original.png",
    "company_light": "company/fitsiz-company-color-on-light-original.png",
    "mono_dark": "monogram/fs-monogram-color-on-dark-original.png",
    "mono_light": "monogram/fs-monogram-color-on-light-original.png",
    "mono_white": "monogram/fs-monogram-mono-white-original.png",
}

# (файл, задача, фон) — порядок = порядок в README
OUTPUTS = []

# Векторные SVG: обводка растровых мастеров (potrace), цвета брендбука #121212 и #42BA1A,
# совпадение с мастером по площади (IoU) ≥ 0,997. Первый выбор для сайта и печати.
VECTORS = []
for _d, _base, _task in (("primary", "fitsiz-logo", "Основной логотип, вектор: сайт, печать, вывески"),
                         ("company", "fitsiz-company", "«fitsiz company», вектор: официальные материалы, печать"),
                         ("monogram", "fs-monogram", "Монограмма FS, вектор: иконки, сувениры, тиснение")):
    for _v, _bg in (("color-on-light", "прозрачный, для светлого фона"), ("color-on-dark", "прозрачный, для тёмного фона"),
                    ("mono-black", "прозрачный, одноцветный чёрный"), ("mono-white", "прозрачный, одноцветный белый")):
        VECTORS.append((f"{_d}/{_base}-{_v}.svg", _task, _bg))

# Файлы из tools/render_brand_assets.mjs: (файл, задача, фон)
RENDERED = [
    ("og/og-dark-aurora-1200x630.png", "Превью ссылки сайта (Open Graph), основное", "аврора тёмная"),
    ("og/og-light-aurora-1200x630.png", "Превью ссылки каталога (Open Graph)", "аврора светлая"),
    ("og/og-app-uv-1200x630.png", "Превью ссылки FITSIZ.APP (Open Graph)", "ультрафиолет"),
    ("social/avatar-aurora-400.png", "Аватар, основной: Telegram, VK, YouTube, WhatsApp, Instagram", "аврора"),
    ("social/avatar-aurora-800.png", "Аватар, основной: Telegram, VK, YouTube, WhatsApp, Instagram", "аврора"),
    ("social/avatar-aurora-1080.png", "Аватар, основной: Telegram, VK, YouTube, WhatsApp, Instagram", "аврора"),
    ("social/avatar-uv-400.png", "Аватар для акций и промо", "ультрафиолет"),
    ("social/avatar-uv-800.png", "Аватар для акций и промо", "ультрафиолет"),
    ("social/avatar-uv-1080.png", "Аватар для акций и промо", "ультрафиолет"),
    ("favicon/apple-touch-icon-aurora.png", "Иконка на экране iPhone и iPad, основная", "аврора"),
    ("favicon/android-chrome-192-aurora.png", "Иконка Android и PWA, основная", "аврора"),
    ("favicon/android-chrome-512-aurora.png", "Иконка Android и PWA, основная", "аврора"),
    ("favicon/maskable-512-aurora.png", "Адаптивная иконка Android (maskable), основная", "аврора"),
]


def master(key):
    return Image.open(os.path.join(L, MASTERS[key])).convert("RGBA")


def scaled(im, width=None, height=None):
    w, h = im.size
    if width is None:
        width = round(w * height / h)
    if height is None:
        height = round(h * width / w)
    if width > 2 * w or height > 2 * h:
        raise SystemExit(f"Увеличение больше 2× запрещено: {w}×{h} → {width}×{height}")
    return im.resize((width, height), Image.LANCZOS)


def save(im, rel, task, bg):
    path = os.path.join(L, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path, optimize=True)
    OUTPUTS.append({"file": rel, "task": task, "size": f"{im.size[0]}×{im.size[1]}", "bg": bg})


def on_canvas(mark, size, bg, content_w=None, content_h=None):
    """Знак по центру холста size, вписанный в content_w × content_h."""
    W, H = size
    w, h = mark.size
    k = min((content_w or W) / w, (content_h or H) / h)
    m = scaled(mark, width=max(1, round(w * k)), height=max(1, round(h * k)))
    canvas = Image.new("RGBA", size, bg)
    canvas.alpha_composite(m, ((W - m.size[0]) // 2, (H - m.size[1]) // 2))
    return canvas


def build():
    OUTPUTS.clear()
    # primary: прозрачный фон, ширина @1x 480 px
    for key, name, bg in [
        ("logo_dark", "fitsiz-logo-color-on-dark", "прозрачный, для тёмного фона"),
        ("logo_light", "fitsiz-logo-color-on-light", "прозрачный, для светлого фона"),
        ("logo_mono_white", "fitsiz-logo-mono-white", "прозрачный, одноцветный белый"),
    ]:
        for mult in (1, 2, 4):
            save(scaled(master(key), width=480 * mult), f"primary/{name}@{mult}x.png", "Основной логотип: сайт, документы, презентации", bg)
    for mult in (1, 2, 4):
        save(scaled(master("company_light"), width=480 * mult), f"company/fitsiz-company-color-on-light@{mult}x.png",
             "«fitsiz company»: официальные и юридические материалы", "прозрачный, для светлого фона")

    # monogram
    for key, name, bg in [
        ("mono_dark", "fs-monogram-color-on-dark", "прозрачный, для тёмного фона"),
        ("mono_light", "fs-monogram-color-on-light", "прозрачный, для светлого фона"),
        ("mono_white", "fs-monogram-mono-white", "прозрачный, одноцветный белый"),
    ]:
        for w in (256, 512, 1024):
            save(scaled(master(key), width=w), f"monogram/{name}-{w}.png", "Монограмма: компактные места", bg)
    for s in (512, 1024):
        save(on_canvas(master("mono_dark"), (s, s), DARK, content_w=0.62 * s), f"monogram/fs-monogram-square-dark-{s}.png",
             "Монограмма в квадрате", "#121212")
        save(on_canvas(master("mono_light"), (s, s), WHITE, content_w=0.62 * s), f"monogram/fs-monogram-square-light-{s}.png",
             "Монограмма в квадрате", "#FFFFFF")

    # favicon: монограмма на #121212, без прозрачности
    fav = {s: on_canvas(master("mono_dark"), (s, s), DARK, content_w=0.86 * s) for s in (16, 32, 48)}
    for s, im in fav.items():
        save(im.convert("RGB"), f"favicon/favicon-{s}.png", "Иконка вкладки браузера", "#121212")
    ico_path = os.path.join(L, "favicon", "favicon.ico")
    on_canvas(master("mono_dark"), (256, 256), DARK, content_w=0.86 * 256).convert("RGB").save(
        ico_path, sizes=[(16, 16), (32, 32), (48, 48)])
    OUTPUTS.append({"file": "favicon/favicon.ico", "task": "Иконка вкладки браузера", "size": "16, 32, 48", "bg": "#121212"})
    save(on_canvas(master("mono_dark"), (180, 180), DARK, content_w=0.70 * 180).convert("RGB"), "favicon/apple-touch-icon.png",
         "Иконка на экране iPhone и iPad", "#121212")
    for s in (192, 512):
        save(on_canvas(master("mono_dark"), (s, s), DARK, content_w=0.70 * s).convert("RGB"), f"favicon/android-chrome-{s}.png",
             "Иконка Android и PWA", "#121212")
    # maskable: знак целиком в круге безопасной зоны (диаметр 80 %)
    save(on_canvas(master("mono_dark"), (512, 512), DARK, content_w=0.60 * 512).convert("RGB"), "favicon/maskable-512.png",
         "Адаптивная иконка Android (maskable)", "#121212")
    manifest = {
        "name": "FITSIZ",
        "short_name": "FITSIZ",
        "icons": [
            {"src": "android-chrome-192-aurora.png", "sizes": "192x192", "type": "image/png"},
            {"src": "android-chrome-512-aurora.png", "sizes": "512x512", "type": "image/png"},
            {"src": "maskable-512-aurora.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        ],
        "theme_color": "#121212",
        "background_color": "#121212",
        "display": "standalone",
    }
    with open(os.path.join(L, "favicon", "site.webmanifest"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # social: квадрат, который площадки обрезают в круг; знак внутри круга с полем ≥ 15 %
    for s in (400, 800, 1080):
        save(on_canvas(master("mono_dark"), (s, s), DARK, content_w=0.56 * s).convert("RGB"), f"social/avatar-dark-{s}.png",
             "Аватар: Telegram, VK, YouTube, WhatsApp, Instagram", "#121212")
    save(on_canvas(master("mono_light"), (1080, 1080), WHITE, content_w=0.56 * 1080).convert("RGB"), "social/avatar-light-1080.png",
         "Аватар на белом", "#FFFFFF")

    # og: 1200×630, логотип по центру, ширина 56 %
    save(on_canvas(master("logo_dark"), (1200, 630), DARK, content_w=0.56 * 1200).convert("RGB"), "og/og-dark-1200x630.png",
         "Превью ссылки (Open Graph)", "#121212")
    save(on_canvas(master("logo_light"), (1200, 630), LIGHT_BG, content_w=0.56 * 1200).convert("RGB"), "og/og-light-1200x630.png",
         "Превью ссылки (Open Graph)", "#F3F5F2")
    og_app = Image.open(os.path.join(L, "og", "fitsiz-og-image-app.png"))
    OUTPUTS.append({"file": "og/fitsiz-og-image-app.png", "task": "Превью ссылки FITSIZ.APP", "size": f"{og_app.size[0]}×{og_app.size[1]}", "bg": "#121212"})

    for rel, task, bg in RENDERED:
        p = os.path.join(L, rel)
        if not os.path.exists(p):
            raise SystemExit(f"Нет {rel}: запустите node tools/render_brand_assets.mjs")
        im = Image.open(p)
        OUTPUTS.append({"file": rel, "task": task, "size": f"{im.size[0]}×{im.size[1]}", "bg": bg, "rendered": True})

    for rel, task, bg in VECTORS:
        p = os.path.join(L, rel)
        if not os.path.exists(p):
            raise SystemExit(f"Нет {rel}")
        vb = re.search(r'viewBox="0 0 (\d+) (\d+)"', open(p, encoding="utf-8").read())
        OUTPUTS.append({"file": rel, "task": task, "size": f"{vb.group(1)}×{vb.group(2)} (вектор)", "bg": bg, "vector": True})

    for key, rel in MASTERS.items():
        im = Image.open(os.path.join(L, rel))
        OUTPUTS.append({"file": rel, "task": "Мастер-растр (исходник для печати и сборки)", "size": f"{im.size[0]}×{im.size[1]}", "bg": "прозрачный"})

    with open(os.path.join(L, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(OUTPUTS, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"brand/logos: {len(OUTPUTS)} файлов")


def check():
    """Каждый файл из manifest.json и из README существует, размер совпадает, знак не обрезан."""
    import re
    items = json.load(open(os.path.join(L, "manifest.json"), encoding="utf-8"))
    errors = []
    for it in items:
        p = os.path.join(L, it["file"])
        if not os.path.exists(p):
            errors.append(f"нет файла {it['file']}")
            continue
        if it.get("vector"):
            txt = open(p, encoding="utf-8").read()
            if "<path" not in txt or "viewBox" not in txt:
                errors.append(f"{it['file']}: не похож на SVG-логотип")
            continue
        if p.endswith(".ico"):
            sizes = sorted(Image.open(p).info.get("sizes", []))
            if sizes != [(16, 16), (32, 32), (48, 48)]:
                errors.append(f"{it['file']}: размеры {sizes}")
            continue
        im = Image.open(p)
        if f"{im.size[0]}×{im.size[1]}" != it["size"]:
            errors.append(f"{it['file']}: {im.size} вместо {it['size']}")
        if it["bg"].startswith("прозрачный"):
            if "A" not in im.getbands() or im.getchannel("A").getextrema()[0] != 0:
                errors.append(f"{it['file']}: нет прозрачности")
        elif it.get("rendered"):
            pass  # фон-градиент и фото у края — замысел обложки
        else:
            # знак не касается края холста: крайние пиксели — цвет фона
            rgb = im.convert("RGB")
            bgc = rgb.getpixel((0, 0))
            W, H = rgb.size
            edge = [rgb.getpixel((x, y)) for x in range(W) for y in (0, H - 1)] + \
                   [rgb.getpixel((x, y)) for y in range(H) for x in (0, W - 1)]
            if any(max(abs(a - b) for a, b in zip(c, bgc)) > 24 for c in edge) and "og-image-app" not in p:
                errors.append(f"{it['file']}: знак касается края")
    readme = open(os.path.join(L, "README.md"), encoding="utf-8").read()
    listed = {it["file"] for it in items}
    for link in re.findall(r"\]\(([^)#]+)\)", readme):
        if not link.startswith("http") and not link.startswith("..") and link not in listed and not os.path.exists(os.path.join(L, link)):
            errors.append(f"README ссылается на отсутствующий {link}")
    for it in items:
        if it["file"] not in readme:
            errors.append(f"README не упоминает {it['file']}")
    print(f"Проверено файлов: {len(items)}, ошибок: {len(errors)}")
    for e in errors:
        print("  ", e)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    check() if "--check" in sys.argv else build()
