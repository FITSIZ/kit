#!/usr/bin/env python3
"""Проверка загрузки в Timeweb по tools/timeweb-upload-list.csv: HEAD 200, Content-Length, ETag = MD5, Content-Type.

    python3 tools/check_timeweb_upload.py
"""
import concurrent.futures
import csv
import os
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = [r for r in csv.DictReader(open(os.path.join(ROOT, "tools", "timeweb-upload-list.csv"), encoding="utf-8"))
        if r.get("status", "active") == "active"]  # строки removed-* удалены из хранилища намеренно


def check(r):
    try:
        with urllib.request.urlopen(urllib.request.Request(r["public_url"], method="HEAD"), timeout=30) as resp:
            h = resp.headers
            problems = []
            if h.get("Content-Length") != r["bytes"]:
                problems.append(f"размер {h.get('Content-Length')} ≠ {r['bytes']}")
            if h.get("ETag", "").strip('"') != r["md5"]:
                problems.append(f"ETag {h.get('ETag')} ≠ MD5")
            if (h.get("Content-Type") or "").split(";")[0] != r["content_type"]:
                problems.append(f"Content-Type {h.get('Content-Type')}")
            return r["bucket_key"], resp.status, problems
    except urllib.error.HTTPError as e:
        return r["bucket_key"], e.code, ["нет объекта"]


with concurrent.futures.ThreadPoolExecutor(8) as ex:
    res = list(ex.map(check, rows))
ok = [x for x in res if x[1] == 200 and not x[2]]
for key, code, problems in res:
    if code != 200 or problems:
        print(code, key, "; ".join(problems))
print(f"Проверено {len(res)}: в порядке {len(ok)}")
sys.exit(0 if len(ok) == len(res) else 1)
