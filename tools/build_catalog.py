#!/usr/bin/env python3
"""Визуальный каталог FITSIZ в стиле FITSIZ Design System 2027.

Собирает products/catalog/index.html (каталог для сайта и GitHub Pages) и
products/catalog/print.html (вёрстка для PDF) из:
  - products/index.json и products/<артикул>/product.json — все факты о товаре;
  - products/catalog/catalog-meta.json — группа, подзаголовок, связанные позиции, превью.

Данные встраиваются в HTML как JSON, поэтому страница открывается и из файла.
Крупные изображения не встраиваются: превью — WebP 896×640 из products/catalog-assets/previews,
оригиналы — прямые ссылки Timeweb из поля gallery[].url.

    python3 tools/build_catalog.py
    python3 tools/build_catalog.py --check
"""
import html
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "products", "catalog")
VERSION = "2027.1.0"
DATE = "2026-11-27"


def load():
    idx = json.load(open(os.path.join(ROOT, "products", "index.json"), encoding="utf-8"))
    meta = json.load(open(os.path.join(OUT, "catalog-meta.json"), encoding="utf-8"))["items"]
    items = []
    for e in idx["products"]:
        p = json.load(open(os.path.join(ROOT, e["product_json"]), encoding="utf-8"))
        sku = e["product_json"].split("/")[1]
        m = meta[sku]
        gallery = []
        for g in sorted(p.get("gallery") or [], key=lambda g: g.get("position", 0)):
            prev = m["previews"].get(g["url"])
            if not prev:
                sys.exit(f"{sku}: нет превью для {g['url']}")
            if not os.path.exists(os.path.normpath(os.path.join(OUT, prev))):
                sys.exit(f"{sku}: нет файла {prev}")
            gallery.append({"label": g.get("label"), "view": g.get("view"), "url": g["url"], "preview": prev})
        specs = [[k, v] for k, v in p["specifications"].items() if v not in (None, "")]
        review = list(p.get("review") or [])
        for k in ("data_availability_note",):
            if p.get(k):
                review.append(p[k])
        if m.get("note"):
            review.append(m["note"])
        items.append({
            "sku": p["sku"], "folder": sku, "aliases": p.get("sku_aliases") or [],
            "model": p["model"], "category": p["category"], "group": m["group"], "sub": m["sub"],
            "description": p.get("description") or "", "specs": specs, "gallery": gallery,
            "review": review, "related": m["related"],
            "compatible": [c["sku"] for c in (p.get("compatible_masks") or [])],
            "unconfirmed": p.get("unconfirmed_fields") or [],
        })
    return {"version": VERSION, "date": DATE, "pdf": idx.get("pdf_url"), "products": items}


HEAD = """<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://fitsiz.github.io/kit/brand/logos/og/og-light-aurora-1200x630.png">
<link rel="icon" href="../../brand/logos/favicon/favicon-32.png" type="image/png">
<link rel="apple-touch-icon" href="../../brand/logos/favicon/apple-touch-icon-aurora.png">
<link rel="stylesheet" href="../../design-system/fonts/fonts.css">
<link rel="stylesheet" href="../../design-system/tokens/tokens.css">
<link rel="stylesheet" href="../../design-system/css/fitsiz.css">
<link rel="stylesheet" href="../../design-system/reference/reference.css">
<link rel="stylesheet" href="catalog.css">
</head>
"""

INDEX_BODY = """<body>
<div class="cat-wrap">
<div class="cat-bar"><div class="pane glass">
  <a class="brand" href="#" aria-label="Каталог FITSIZ"><img class="logo-d" src="../../brand/logos/primary/fitsiz-logo-color-on-dark@1x.png" alt="FITSIZ"><img class="logo-l" src="../../brand/logos/primary/fitsiz-logo-color-on-light@1x.png" alt="FITSIZ"></a>
  <span class="t">Каталог продукции</span>
  <div class="seg" role="group" aria-label="Тема"><button type="button" id="t-dark" aria-pressed="true">Тёмная</button><button type="button" id="t-light" aria-pressed="false">Светлая</button></div>
  <a class="btn btn-green btn-sm" id="pdf" href="#" target="_blank" rel="noopener"><svg class="i"><use href="#dl"/></svg><span>PDF</span></a>
</div></div>
<main id="main" tabindex="-1"></main>
<footer class="cat-foot"><span>FITSIZ · каталог продукции · выпуск <span id="ver"></span>. Характеристики — из <a href="../index.json">products/index.json</a> и карточек по артикулу. Оригиналы изображений — Timeweb Cloud Storage.</span><span>Отдел продаж — опт, дилеры, сотрудничество: <a href="tel:+79256735559">+7 (925) 673-55-59</a> · <a href="mailto:sales@fitsiz.ru">sales@fitsiz.ru</a> · <a href="https://t.me/TPKFitsiz">Telegram</a> · <a href="https://max.ru/u/f9LHodD0cOJ9IkoQA3U_YuMMh1dIFKU_lTfdMiNoSCyUi5x8CAq4RVzbPtY">МАКС</a></span><span>Данные для сайта: <a href="../../exports/catalog.json">JSON</a> · <a href="../../exports/catalog.csv">CSV</a> · <a href="../../exports/catalog.xlsx">Excel</a> · <a href="../../README.md">FITSIZ Kit</a> · <a href="../../design-system/README.md">FITSIZ Design System 2027</a></span></footer>
</div>
{sprite}
<script type="application/json" id="data">{data}</script>
<script>
(function(){
  var D = JSON.parse(document.getElementById('data').textContent), P = D.products;
  var bySku = {}; P.forEach(function(p){ bySku[p.folder] = p; bySku[p.sku] = p; });
  var root = document.documentElement, main = document.getElementById('main');
  document.getElementById('ver').textContent = D.version;
  document.getElementById('pdf').href = D.pdf;
  var GROUPS = [['all','Все'],['Маски','Маски'],['Защитные стёкла','Стёкла'],['Крепления','Крепления']];
  var state = { group: 'all', q: '' };
  function esc(s){ return String(s == null ? '' : s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function norm(s){ return String(s == null ? '' : s).toLowerCase().replace(/ё/g,'е').replace(/[сc]/g,'c').replace(/[хx×]/g,'x').replace(/,/g,'.').replace(/[^a-zа-я0-9.]/g,''); }
  function spec(p, k){ for (var i = 0; i < p.specs.length; i++) if (p.specs[i][0] === k) return p.specs[i][1]; return null; }
  function chips(p){
    var out = [];
    if (p.category === 'mask') {
      var din = spec(p,'Степени затемнения'), s = spec(p,'Количество сенсоров');
      if (din && din !== '-') out.push(din);
      if (s && s !== '-') out.push('Сенсоров: ' + s);
    } else {
      var n = spec(p,'Количество, шт.'); if (n) out.push(n + ' шт.');
    }
    return out.map(function(t){ return '<span class="tag">' + esc(t) + '</span>'; }).join('');
  }
  function count(g){ return g === 'all' ? P.length : P.filter(function(p){ return p.group === g; }).length; }
  function matches(){
    var q = norm(state.q);
    return P.filter(function(p){
      if (state.group !== 'all' && p.group !== state.group) return false;
      if (!q) return true;
      return [p.sku, p.model, p.sub, p.description].concat(p.aliases).some(function(v){ return norm(v).indexOf(q) >= 0; });
    });
  }
  function card(p){
    var g = p.gallery[0];
    return '<a class="pcard" href="#' + esc(p.folder) + '"><div class="im"><img loading="lazy" width="896" height="640" src="' + esc(g ? g.preview : '') + '" alt=""></div>' +
      '<div class="tx"><span class="mono faint">' + esc(p.sku) + '</span><b>' + esc(p.model) + '</b><span class="small muted">' + esc(p.sub) + '</span><div class="chips">' + chips(p) + '</div></div></a>';
  }
  function renderGrid(){
    var list = matches(), grid = document.getElementById('grid');
    grid.innerHTML = list.map(card).join('');
    document.getElementById('found').textContent = 'Найдено: ' + list.length;
    document.getElementById('empty').hidden = list.length > 0;
  }
  function listView(){
    document.title = 'Каталог продукции FITSIZ';
    main.innerHTML =
      '<header class="cat-hero"><div class="aurora"></div>' +
        '<div class="in"><p class="eyebrow">FITSIZ · каталог продукции · ' + esc(D.date.split('-').reverse().join('.')) + '</p>' +
        '<h1>Маски-хамелеоны, стёкла и крепления</h1>' +
        '<p class="lede">' + count('Маски') + ' сварочных масок, ' + count('Защитные стёкла') + ' комплектов защитных стёкол и ' + count('Крепления') + ' крепления. Характеристики по артикулу, оригинальные фото и совместимость.</p>' +
        '<div class="tools glass"><div class="inp"><svg class="i"><use href="#search"/></svg><input id="q" type="search" placeholder="Модель или артикул, например FSC-C777" aria-label="Поиск по модели или артикулу"></div>' +
        '<div class="seg" role="group" aria-label="Группа">' + GROUPS.map(function(g){ return '<button type="button" data-g="' + esc(g[0]) + '" aria-pressed="' + (state.group === g[0]) + '">' + esc(g[1]) + ' <span class="faint">' + count(g[0]) + '</span></button>'; }).join('') + '</div></div></div>' +
      '</header>' +
      '<section class="cat-list"><p class="small muted" id="found"></p><div class="pgrid" id="grid"></div>' +
      '<div class="panel" id="empty" hidden><b>По этому запросу позиций нет</b><span class="small muted">Проверьте артикул или сбросьте фильтр.</span><button class="btn btn-line btn-sm" type="button" id="reset" style="justify-self:start"><span>Сбросить</span></button></div></section>';
    var q = document.getElementById('q'); q.value = state.q;
    q.addEventListener('input', function(){ state.q = q.value; renderGrid(); });
    main.querySelectorAll('.seg button').forEach(function(b){ b.addEventListener('click', function(){ state.group = b.getAttribute('data-g'); main.querySelectorAll('.seg button').forEach(function(x){ x.setAttribute('aria-pressed', x === b); }); renderGrid(); }); });
    document.getElementById('reset').addEventListener('click', function(){ state.q = ''; state.group = 'all'; listView(); });
    renderGrid();
  }
  function mini(sku){
    var p = bySku[sku]; if (!p) return '';
    var g = p.gallery[0];
    return '<a class="ccard" href="#' + esc(p.folder) + '"><div class="im"><img loading="lazy" src="' + esc(g ? g.preview : '') + '" alt=""></div><div><b>' + esc(p.model) + '</b><span class="small muted mono">' + esc(p.sku) + '</span></div></a>';
  }
  function detailView(p){
    document.title = p.model + ' · ' + p.sku + ' · каталог FITSIZ';
    var g0 = p.gallery[0] || {};
    var thumbs = p.gallery.map(function(g, i){ return '<button type="button" class="th" data-i="' + i + '" aria-pressed="' + (i === 0) + '" aria-label="' + esc(g.label) + '"><img loading="lazy" src="' + esc(g.preview) + '" alt=""></button>'; }).join('');
    var rows = p.specs.map(function(s){ return '<tr><td>' + esc(s[0]) + '</td><td>' + esc(s[1]) + '</td></tr>'; }).join('');
    var rel = p.related.concat(p.compatible).filter(function(s, i, a){ return a.indexOf(s) === i && bySku[s]; });
    var review = p.review.length ? '<div class="note"><b>Примечания</b>' + p.review.map(function(r){ return '<span>' + esc(r) + '</span>'; }).join('') + '</div>' : '';
    main.innerHTML =
      '<div class="cat-detail"><a class="btn btn-line btn-sm back" href="#"><svg class="i" style="transform:rotate(180deg)"><use href="#chev"/></svg><span>Весь каталог</span></a>' +
      '<article class="paper">' +
        '<div class="ph-head"><div class="r"><img src="../../brand/logos/primary/fitsiz-logo-color-on-dark@1x.png" alt="FITSIZ"><span class="tag solid-uv sku">' + esc(p.sku) + '</span></div>' +
        '<h4>' + esc(p.model) + '</h4><span class="sub">' + esc(p.sub) + '</span></div>' +
        '<div class="bd"><div class="media"><a class="pic" id="pic" href="' + esc(g0.url) + '" target="_blank" rel="noopener" title="Открыть оригинал"><img id="big" src="' + esc(g0.preview) + '" alt="' + esc(g0.label) + '"></a>' +
          '<span class="cap" id="cap">' + esc(g0.label) + '</span><div class="thumbs">' + thumbs + '</div></div>' +
          '<div class="info"><p class="desc">' + esc(p.description) + '</p>' +
          '<table class="spec"><tbody>' + rows + '</tbody></table>' + review + '</div></div>' +
        '<div class="ft"><span class="small" style="color:#5E635D">Изображения — оригиналы PNG в Timeweb Cloud Storage. Значение «-» — обозначение исходной таблицы.</span>' +
        '<div class="row"><a class="btn btn-line btn-sm" style="color:#121212;--fz-line-2:rgba(18,18,18,.16)" href="../' + esc(p.folder) + '/product.json"><span>Данные JSON</span></a>' +
        '<a class="btn btn-line btn-sm" style="color:#121212;--fz-line-2:rgba(18,18,18,.16)" href="../' + esc(p.folder) + '/README.md"><span>Карточка</span></a>' +
        '<a class="btn btn-green btn-sm" id="orig" href="' + esc(g0.url) + '" target="_blank" rel="noopener"><svg class="i"><use href="#dl"/></svg><span>Оригинал PNG</span></a></div></div>' +
      '</article>' +
      (rel.length ? '<section class="rel"><h3>Совместимые и связанные позиции</h3><div class="catalog">' + rel.map(mini).join('') + '</div></section>' : '') +
      '</div>';
    main.querySelectorAll('.thumbs .th').forEach(function(b){ b.addEventListener('click', function(){
      var g = p.gallery[+b.getAttribute('data-i')];
      document.getElementById('big').src = g.preview; document.getElementById('big').alt = g.label;
      document.getElementById('pic').href = g.url; document.getElementById('orig').href = g.url;
      document.getElementById('cap').textContent = g.label;
      main.querySelectorAll('.thumbs .th').forEach(function(x){ x.setAttribute('aria-pressed', x === b); });
    }); });
  }
  function route(){
    var id = decodeURIComponent(location.hash.slice(1)), p = bySku[id] || bySku[id.toUpperCase()];
    if (p) detailView(p); else listView();
    if (p) window.scrollTo(0, 0);
  }
  function setTheme(t){ root.setAttribute('data-theme', t); document.getElementById('t-dark').setAttribute('aria-pressed', t === 'dark'); document.getElementById('t-light').setAttribute('aria-pressed', t === 'light'); try { localStorage.setItem('fz-theme', t); } catch (e) {} }
  var saved = null; try { saved = localStorage.getItem('fz-theme'); } catch (e) {}
  var q = new URLSearchParams(location.search);
  if (q.get('theme')) setTheme(q.get('theme')); else if (saved) setTheme(saved);
  else if (window.matchMedia && matchMedia('(prefers-color-scheme: light)').matches) { document.getElementById('t-light').setAttribute('aria-pressed', 'true'); document.getElementById('t-dark').setAttribute('aria-pressed', 'false'); }
  document.getElementById('t-dark').onclick = function(){ setTheme('dark'); };
  document.getElementById('t-light').onclick = function(){ setTheme('light'); };
  window.addEventListener('hashchange', route);
  route();
})();
</script>
</body>
</html>
"""

SPRITE = """<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="search" viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></symbol>
  <symbol id="chev" viewBox="0 0 24 24"><path d="m9 6 6 6-6 6"/></symbol>
  <symbol id="dl" viewBox="0 0 24 24"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></symbol>
</svg>"""


def print_html(data):
    """Вёрстка для PDF: обложка и по одной позиции на страницу, светлая и непрозрачная (правило КП)."""
    pages = []
    groups = {}
    for p in data["products"]:
        groups.setdefault(p["group"], []).append(p)
    toc = "".join(
        f'<div class="toc-g"><h3>{html.escape(g)}</h3>' + "".join(
            f'<div class="toc-i"><span class="mono">{html.escape(p["sku"])}</span><span>{html.escape(p["model"])}</span></div>' for p in items) + "</div>"
        for g, items in groups.items())
    pages.append(f"""<section class="pg cover"><div class="aurora-l"></div>
<img class="lg" src="../../brand/logos/primary/fitsiz-logo-color-on-light@2x.png" alt="FITSIZ">
<div class="cv"><p class="eyebrow">Каталог продукции · выпуск {data['version']} · {'.'.join(reversed(data['date'].split('-')))}</p>
<h1>Маски-хамелеоны, стёкла и крепления</h1>
<p class="lede">{len(groups.get('Маски', []))} сварочных масок, {len(groups.get('Защитные стёкла', []))} комплектов защитных стёкол, {len(groups.get('Крепления', []))} крепления. Характеристики по артикулу и совместимость.</p></div>
<div class="toc">{toc}</div>
<p class="foot">Характеристики, фото и выгрузки: github.com/FITSIZ/kit</p></section>""")
    for p in data["products"]:
        g = p["gallery"]
        main_img = g[0]["preview"] if g else ""
        thumbs = "".join(f'<figure><img src="{html.escape(x["preview"])}" alt=""><figcaption>{html.escape(x["label"] or "")}</figcaption></figure>' for x in g[1:5])
        rows = "".join(f'<div class="r"><span>{html.escape(k)}</span><b>{html.escape(str(v))}</b></div>' for k, v in p["specs"])
        rel = [s for s in dict.fromkeys(p["related"] + p["compatible"])]
        names = {q["folder"]: q for q in data["products"]}
        rel_html = ", ".join(f'{html.escape(names[s]["model"])} ({html.escape(names[s]["sku"])})' for s in rel if s in names)
        review = "".join(f"<li>{html.escape(r)}</li>" for r in p["review"])
        pages.append(f"""<section class="pg item">
<header class="ihead"><img src="../../brand/logos/primary/fitsiz-logo-color-on-dark@1x.png" alt="FITSIZ"><span class="grp">{html.escape(p['group'])}</span>
<span class="sku">{html.escape(p['sku'])}</span><h2>{html.escape(p['model'])}</h2><span class="sub">{html.escape(p['sub'])}</span></header>
<div class="bd"><div class="media"><div class="pic"><img src="{html.escape(main_img)}" alt=""></div><div class="th">{thumbs}</div></div>
<div class="info"><p class="desc">{html.escape(p['description'])}</p><div class="specgrid{' two' if len(p['specs']) > 14 else ''}">{rows}</div>
{f'<p class="rel"><b>Совместимые и связанные:</b> {rel_html}</p>' if rel_html else ''}
{f'<ul class="rv">{review}</ul>' if review else ''}</div></div>
<footer class="pf"><span>FITSIZ · каталог продукции {data['version']}</span><span>Оригиналы фото и данные: github.com/FITSIZ/kit/tree/main/products/{html.escape(p['folder'])}</span></footer></section>""")
    return (HEAD.format(title="FITSIZ · каталог продукции · печать", desc="Вёрстка PDF-каталога FITSIZ")
            .replace('<link rel="stylesheet" href="catalog.css">', '<link rel="stylesheet" href="print.css">')
            .replace('<link rel="stylesheet" href="../../design-system/reference/reference.css">\n', '')
            + '<body class="print">\n' + "\n".join(pages) + "\n</body>\n</html>\n")


def build():
    data = load()
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    index = HEAD.format(title="Каталог продукции FITSIZ",
                        desc="Сварочные маски-хамелеоны, защитные стёкла и крепления FITSIZ: характеристики по артикулу, фото и совместимость.") \
        + INDEX_BODY.replace("{sprite}", SPRITE).replace("{data}", blob)
    return {os.path.join(OUT, "index.html"): index, os.path.join(OUT, "print.html"): print_html(data)}


def main():
    out = build()
    if "--check" in sys.argv:
        bad = [os.path.relpath(p, ROOT) for p, c in out.items() if not os.path.exists(p) or open(p, encoding="utf-8").read() != c]
        print("Каталог соответствует product.json" if not bad else "Нужно пересобрать: " + ", ".join(bad))
        sys.exit(1 if bad else 0)
    for p, c in out.items():
        with open(p, "w", encoding="utf-8") as f:
            f.write(c)
    n = len(load()["products"])
    print(f"products/catalog: {n} позиций → index.html, print.html")


if __name__ == "__main__":
    main()
