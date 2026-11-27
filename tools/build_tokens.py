#!/usr/bin/env python3
"""FITSIZ Design System 2027: сборка tokens.css и tokens.ts из tokens.json (W3C DTCG).

    python3 tools/build_tokens.py          # собрать
    python3 tools/build_tokens.py --check  # проверить, что css и ts соответствуют json

Имя CSS-переменной токена — $extensions["com.fitsiz"].var.
Точное CSS-значение (радиальные градиенты, тени) — $extensions["com.fitsiz"].css.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "design-system", "tokens")
SRC = os.path.join(DIR, "tokens.json")
EXT = "com.fitsiz"
NATIVE_FONTS = {
    "display": {"400": "RussoOne-Regular"},
    "ui": {"300": "Inter-Light", "400": "Inter-Regular", "500": "Inter-Medium", "600": "Inter-SemiBold", "700": "Inter-Bold"},
    "mono": {"400": "JetBrainsMono-Regular", "500": "JetBrainsMono-Medium"},
}


def load():
    with open(SRC, encoding="utf-8") as f:
        return json.load(f)


def walk(node, path=()):
    if isinstance(node, dict):
        if "$value" in node:
            yield path, node
            return
        for k, v in node.items():
            if not k.startswith("$"):
                yield from walk(v, path + (k,))


def ref_path(value):
    m = re.fullmatch(r"\{([^}]+)\}", value) if isinstance(value, str) else None
    return m.group(1).split(".") if m else None


def get(tokens, path):
    node = tokens
    for p in path:
        node = node[p]
    return node


def ext(tok, key):
    return tok.get("$extensions", {}).get(EXT, {}).get(key)


def dim(v):
    return f"{v['value']}{v['unit']}"


def num(x):
    s = f"{x}"
    return s[1:] if s.startswith("0.") else s


def css_value(tokens, tok):
    ref = ref_path(tok["$value"])
    if ref:
        target = get(tokens, ref)
        var = ext(target, "var")
        return f"var({var})" if var else css_value(tokens, target)
    if ext(tok, "css"):
        return ext(tok, "css")
    t, v = tok["$type"], tok["$value"]
    if t in ("dimension", "duration"):
        return dim(v)
    if t == "shadow":
        return ", ".join(("inset " if s.get("inset") else "") +
                         f"{dim(s['offsetX'])} {dim(s['offsetY'])} {dim(s['blur'])} {dim(s['spread'])} {s['color']}" for s in v)
    if t == "gradient":
        return "linear-gradient(180deg, " + ", ".join(f"{s['color']} {round(s['position'] * 100)}%" for s in v) + ")"
    if t == "fontFamily":
        return ", ".join(f'"{f}"' if " " in f else f for f in v)
    if t == "cubicBezier":
        return "cubic-bezier(" + ",".join(num(x) for x in v) + ")"
    return str(v)


def build_css(tokens):
    common, themes = [], {"dark": [], "light": []}
    for path, tok in walk(tokens):
        var = ext(tok, "var")
        if not var:
            continue
        line = f"  {var}: {css_value(tokens, tok)};"
        if path[0] == "theme":
            themes[path[1]].append(line)
        else:
            common.append(line)
    light = themes["light"]
    meta = tokens["meta"]
    head = (f"/* {meta['name']['$value']} · {meta['version']['$value']} · {meta['date']['$value']}\n"
            "   Сгенерировано tools/build_tokens.py из tokens.json. Вручную не править.\n"
            "   Тёмная тема по умолчанию. Светлая — системная настройка или data-theme=\"light\" на <html>.\n"
            "   Плотный режим (без стекла) — класс .solid на <html> или «Уменьшить прозрачность» в системе. */")
    solid = ["  --fz-glass-thin: var(--fz-s2);", "  --fz-glass: var(--fz-s1);", "  --fz-glass-thick: var(--fz-s1);",
             "  --fz-blur-thin: 0px;", "  --fz-blur: 0px;", "  --fz-blur-thick: 0px;"]
    out = [head,
           ":root {", "  color-scheme: dark;", *common, *themes["dark"], "}",
           "@media (prefers-color-scheme: light) {", '  :root:not([data-theme="dark"]) {', "    color-scheme: light;",
           *["  " + l for l in light], "  }", "}",
           ':root[data-theme="light"] {', "  color-scheme: light;", *light, "}",
           ':root[data-theme="dark"] { color-scheme: dark; }',
           ":root.solid, .solid {", *solid, "}",
           "@media (prefers-reduced-transparency: reduce) {", "  :root {", *["  " + l for l in solid], "  }", "}", ""]
    return "\n".join(out)


def ts_value(tokens, tok):
    ref = ref_path(tok["$value"])
    if ref:
        return ts_value(tokens, get(tokens, ref))
    t, v = tok["$type"], tok["$value"]
    if t in ("dimension", "duration"):
        return v["value"]
    if t in ("shadow", "cubicBezier") or ext(tok, "css"):
        return css_value(tokens, tok)
    if t == "gradient":
        return {"css": css_value(tokens, tok), "stops": v}
    if t == "fontFamily":
        return v[0]
    if t == "typography":
        out = {}
        for k, x in v.items():
            r = ref_path(x)
            out[k] = ts_value(tokens, get(tokens, r)) if r else (x["value"] if isinstance(x, dict) else x)
        return out
    return v


def nest(target, path, value):
    for p in path[:-1]:
        target = target.setdefault(p, {})
    target[path[-1]] = value


def build_ts(tokens):
    obj = {}
    for path, tok in walk(tokens):
        nest(obj, path, ts_value(tokens, tok))
    obj["font"]["familyNative"] = NATIVE_FONTS
    meta = tokens["meta"]
    body = json.dumps(obj, ensure_ascii=False, indent=2)
    return (f"// {meta['name']['$value']} · {meta['version']['$value']} · {meta['date']['$value']}\n"
            "// Сгенерировано tools/build_tokens.py из tokens.json. Вручную не править.\n"
            "// React Native / Expo: размеры — числа (dp), длительности — мс.\n"
            "// Тени — строки CSS box-shadow: стиль boxShadow в React Native 0.76+ (новая архитектура).\n"
            "// Градиенты — { css, stops }: stops передайте в LinearGradient (expo-linear-gradient).\n"
            "// Стекло — BlurView (expo-blur) с intensity по glass.blur и цветом заливки theme.*.glass*.\n"
            f"export const tokens = {body} as const;\n\n"
            "export type ThemeName = keyof typeof tokens.theme;\n"
            "export const theme = (name: ThemeName) => tokens.theme[name];\n")


def main():
    tokens = load()
    outputs = {os.path.join(DIR, "tokens.css"): build_css(tokens), os.path.join(DIR, "tokens.ts"): build_ts(tokens)}
    if "--check" in sys.argv:
        bad = [os.path.relpath(p, ROOT) for p, c in outputs.items()
               if not os.path.exists(p) or open(p, encoding="utf-8").read() != c]
        print("tokens.css и tokens.ts соответствуют tokens.json" if not bad else "Нужно пересобрать: " + ", ".join(bad))
        sys.exit(1 if bad else 0)
    for p, c in outputs.items():
        with open(p, "w", encoding="utf-8") as f:
            f.write(c)
    print(f"tokens: {sum(1 for _ in walk(tokens))} токенов → tokens.css, tokens.ts")


if __name__ == "__main__":
    main()
