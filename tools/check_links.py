#!/usr/bin/env python3
"""Проверка ссылок FITSIZ Kit.

    python3 tools/check_links.py            # относительные ссылки и пути в JSON
    python3 tools/check_links.py --external # плюс внешние адреса (HTTP 200)

Проверяются файлы, которые войдут в коммит (git ls-files с учётом .gitignore).
"""
import concurrent.futures
import json
import os
import re
import subprocess
import sys
import unicodedata
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINK_RE = re.compile(r"\]\(([^)\s]+)\)|(?:src|href)=\"([^\"]+)\"|url\(\"?([^\")]+)\"?\)")
PATH_KEYS = {"product_json", "readme", "media", "file", "image", "source", "side_window_drawing"}


def nfc(s):
    return unicodedata.normalize("NFC", s)


def files():
    out = subprocess.check_output(["git", "-C", ROOT, "ls-files", "-z", "--cached", "--others", "--exclude-standard"], text=True)
    return sorted({nfc(f) for f in out.split("\0") if f and os.path.exists(os.path.join(ROOT, f))})


def main():
    external = "--external" in sys.argv
    tracked = files()
    tset = set(tracked)
    dirs = {os.path.dirname(f) for f in tracked}
    while True:
        more = {os.path.dirname(d) for d in dirs} - dirs
        if not more:
            break
        dirs |= more

    def exists(p):
        return p in tset or p.rstrip("/") in dirs

    broken, urls, checked = [], set(), 0
    for f in tracked:
        if f.endswith(".md") or (f.endswith((".html", ".css")) and (f.startswith(("design-system/", "brand/", "products/catalog/")))):
            text = open(os.path.join(ROOT, f), encoding="utf-8").read()
            text = re.sub(r"```.*?```", "", text, flags=re.S)  # примеры кода не проверяются
            for a, b, c in LINK_RE.findall(text):
                link = a or b or c
                if link.startswith(("http://", "https://")):
                    urls.add(link)
                    continue
                if link.startswith(("#", "mailto:", "data:", "'")) or "+" in link or link == "https://…/og-dark-aurora-1200x630.png":
                    continue
                path = nfc(os.path.normpath(os.path.join(os.path.dirname(f), urllib.parse.unquote(link.split("#")[0]))))
                checked += 1
                if not exists(path):
                    broken.append((f, link))
        elif f.endswith(".json") and (f.startswith("products/") or f == "products/index.json"):
            data = json.load(open(os.path.join(ROOT, f), encoding="utf-8"))

            def walk(o, key=""):
                nonlocal checked
                if isinstance(o, dict):
                    for k, v in o.items():
                        walk(v, k)
                elif isinstance(o, list):
                    for v in o:
                        walk(v, key)
                elif isinstance(o, str):
                    if o.startswith(("http://", "https://")):
                        urls.add(o)
                    elif key in PATH_KEYS and o.startswith(("products/", "media/")):
                        checked += 1
                        if not exists(nfc(o)):
                            broken.append((f, o))

            walk(data)

    print(f"Относительных ссылок и путей проверено: {checked}, битых: {len(broken)}")
    for f, link in broken:
        print("  НЕТ ЦЕЛИ", f, "->", urllib.parse.unquote(link))

    bad_ext = []
    if external:
        def probe(u):
            for method in ("HEAD", "GET"):
                try:
                    req = urllib.request.Request(u, method=method, headers={"User-Agent": "fitsiz-kit-linkcheck"})
                    with urllib.request.urlopen(req, timeout=30) as r:
                        return u, r.status
                except urllib.error.HTTPError as e:
                    code = e.code
                    if method == "GET":
                        return u, code
                except Exception as e:  # сеть
                    if method == "GET":
                        return u, type(e).__name__
            return u, "?"

        with concurrent.futures.ThreadPoolExecutor(8) as ex:
            results = list(ex.map(probe, sorted(urls)))
        bad_ext = [(u, c) for u, c in results if c != 200]
        print(f"Внешних адресов проверено: {len(results)}, не 200: {len(bad_ext)}")
        for u, c in bad_ext:
            print("  ", c, u)
    sys.exit(1 if broken else 0)


if __name__ == "__main__":
    main()
