#!/usr/bin/env python3
"""Fold index.html, style.css and app.js into one page: dist/index.html.
Also drops the window.moonDebug line, which only the tests use.
The page still loads its files from data/, so put data/ beside it."""
import os
here = os.path.dirname(os.path.abspath(__file__))
read = lambda n: open(os.path.join(here, n), encoding="utf-8", newline="").read()

js = "".join(l for l in read("app.js").splitlines(keepends=True) if not l.startswith("window.moonDebug="))
page = read("index.html")
for tag, body in (
    ('<link rel="stylesheet" href="style.css">', "<style>" + read("style.css") + "</style>"),
    ('<script type="module" src="app.js"></script>', '<script type="module">' + js + "</script>"),
):
    assert page.count(tag) == 1, tag
    page = page.replace(tag, body)

os.makedirs(os.path.join(here, "dist"), exist_ok=True)
with open(os.path.join(here, "dist", "index.html"), "w", encoding="utf-8", newline="") as f:
    f.write(page)
print("dist/index.html", len(page.encode()), "bytes")
