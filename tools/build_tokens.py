#!/usr/bin/env python3
"""Сборка tokens.css и tokens.ts из design-system/tokens/tokens.json (DTCG).

    python3 tools/build_tokens.py          # собрать
    python3 tools/build_tokens.py --check  # убедиться, что css и ts соответствуют json
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "design-system", "tokens")
SRC = os.path.join(DIR, "tokens.json")
PREFIX = "fz"
NATIVE_FONTS = {
    "heading": {"400": "RussoOne-Regular"},
    "body": {"400": "Inter-Regular", "500": "Inter-Medium", "600": "Inter-SemiBold", "700": "Inter-Bold"},
    "mono": {"400": "JetBrainsMono-Regular", "500": "JetBrainsMono-Medium"},
}


def load():
    return json.load(open(SRC, encoding="utf-8"))


def walk(node, path=()):
    """(путь, токен) для каждого узла с $value."""
    if isinstance(node, dict):
        if "$value" in node:
            yield path, node
            return
        for k, v in node.items():
            if not k.startswith("$"):
                yield from walk(v, path + (k,))


def resolve(tokens, value):
    if isinstance(value, str):
        m = re.fullmatch(r"\{([^}]+)\}", value)
        if m:
            node = tokens
            for part in m.group(1).split("."):
                node = node[part]
            return resolve(tokens, node["$value"])
    return value


def dim(v):
    return f"{v['value']}{v['unit']}"


def css_value(tokens, tok):
    t, v = tok["$type"], resolve(tokens, tok["$value"])
    if t in ("dimension", "duration"):
        return dim(v)
    if t == "shadow":
        if not v:
            return "none"
        return ", ".join(
            ("inset " if s.get("inset") else "") + f"{dim(s['offsetX'])} {dim(s['offsetY'])} {dim(s['blur'])} {dim(s['spread'])} {s['color']}"
            for s in v)
    if t == "gradient":
        stops = ", ".join(f"{s['color']} {round(s['position'] * 100)}%" for s in v)
        return f"linear-gradient(180deg, {stops})"
    if t == "fontFamily":
        return ", ".join(f'"{f}"' if " " in f else f for f in v)
    if t == "cubicBezier":
        return "cubic-bezier(" + ", ".join(str(x) for x in v) + ")"
    return str(v)


def build_css(tokens):
    common, themes = [], {"dark": [], "light": []}
    for path, tok in walk(tokens):
        if path[0] == "meta" or tok["$type"] == "string":
            continue
        if path[0] == "theme":
            name = "--" + PREFIX + "-" + "-".join(path[2:])
            themes[path[1]].append(f"  {name}: {css_value(tokens, tok)};")
        else:
            name = "--" + PREFIX + "-" + "-".join(path)
            common.append(f"  {name}: {css_value(tokens, tok)};")
    version = tokens["meta"]["version"]["$value"]
    out = [
        f"/* FITSIZ Design System {version} — черновик, на согласовании.",
        "   Сгенерировано tools/build_tokens.py из tokens.json. Вручную не править. */",
        ":root {", *common, "}",
        ':root, [data-theme="dark"] {', *themes["dark"], "}",
        '[data-theme="light"] {', *themes["light"], "}",
        "@media (prefers-color-scheme: light) {",
        '  :root:not([data-theme]) {', *["  " + l for l in themes["light"]], "  }",
        "}",
        "/* Плотный режим: стекло заменяется поверхностью. */",
        "@media (prefers-reduced-transparency: reduce) {",
        f"  :root {{ --{PREFIX}-glass: var(--{PREFIX}-surface-1); --{PREFIX}-glass-blur: 0px; }}",
        "}",
        '[data-density="solid"] {',
        f"  --{PREFIX}-glass: var(--{PREFIX}-surface-1);",
        f"  --{PREFIX}-glass-blur: 0px;",
        "}",
        "",
    ]
    return "\n".join(out)


def ts_value(tokens, tok):
    t, v = tok["$type"], resolve(tokens, tok["$value"])
    if t in ("dimension", "duration"):
        return v["value"]
    if t in ("shadow", "gradient", "cubicBezier"):
        return css_value(tokens, tok)
    if t == "fontFamily":
        return v[0]
    return v


def nest(target, path, value):
    for p in path[:-1]:
        target = target.setdefault(p, {})
    target[path[-1]] = value


def build_ts(tokens):
    obj = {}
    for path, tok in walk(tokens):
        nest(obj, path, ts_value(tokens, tok))
    obj.setdefault("font", {})["familyNative"] = NATIVE_FONTS
    body = json.dumps(obj, ensure_ascii=False, indent=2)
    version = tokens["meta"]["version"]["$value"]
    return (
        f"// FITSIZ Design System {version} — черновик, на согласовании.\n"
        "// Сгенерировано tools/build_tokens.py из tokens.json. Вручную не править.\n"
        "// Размеры — числа в px (dp). Тени — строки CSS box-shadow: в React Native\n"
        "// они работают через стиль boxShadow (React Native 0.76+, новая архитектура).\n"
        "// Градиент кнопки — строка CSS; в RN используйте LinearGradient с теми же стопами.\n"
        f"export const tokens = {body} as const;\n\n"
        "export type ThemeName = keyof typeof tokens.theme;\n"
        "export const theme = (name: ThemeName) => tokens.theme[name];\n"
    )


def main():
    tokens = load()
    css, ts = build_css(tokens), build_ts(tokens)
    paths = {os.path.join(DIR, "tokens.css"): css, os.path.join(DIR, "tokens.ts"): ts}
    if "--check" in sys.argv:
        bad = [p for p, c in paths.items() if not os.path.exists(p) or open(p, encoding="utf-8").read() != c]
        print("tokens.css и tokens.ts соответствуют tokens.json" if not bad else "Нужно пересобрать: " + ", ".join(bad))
        sys.exit(1 if bad else 0)
    for p, c in paths.items():
        with open(p, "w", encoding="utf-8") as f:
            f.write(c)
    n = sum(1 for _ in walk(tokens))
    print(f"tokens: {n} токенов → tokens.css, tokens.ts")


if __name__ == "__main__":
    main()
