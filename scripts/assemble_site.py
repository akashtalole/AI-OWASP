"""Assemble the GitHub Pages site: the explorer at the root, the MkDocs guide under guide/.

    python scripts/build_site.py && mkdocs build --strict    # guide  -> site/
    python scripts/build_explorer.py                         # data   -> explorer/js/data/owasp.js
    python scripts/assemble_site.py                          # both   -> public/

Until the explorer was added the guide was served at the site root, so every
guide page also gets a small redirect stub at its old address
(e.g. /llm/2026/ -> /guide/llm/2026/), keeping shared links working. Pages that
moved inside the guide (MOVED) get stubs at both of their old addresses.
"""

from __future__ import annotations

import html
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPLORER = ROOT / "explorer"
GUIDE = ROOT / "site"
OUT = ROOT / "public"
# Old guide page -> its replacement (paths relative to the guide root).
MOVED = {"related": "projects"}

STUB = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Moved to the guide</title>
<link rel="canonical" href="{href}">
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={href}">
<script>location.replace({js} + location.search + location.hash);</script>
</head><body><p>This page moved to <a href="{href}">the guide</a>.</p></body></html>
"""


def main() -> int:
    if not (GUIDE / "index.html").exists():
        print("site/ is missing: run `mkdocs build --strict` first", file=sys.stderr)
        return 1
    if not (EXPLORER / "js" / "data" / "owasp.js").exists():
        print("explorer data is missing: run scripts/build_explorer.py first", file=sys.stderr)
        return 1
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(EXPLORER, OUT)
    shutil.copytree(GUIDE, OUT / "guide")
    # The AI security monitor's command-line runner and its example data, linked from monitor.html.
    shutil.copytree(ROOT / "tools" / "aimon", OUT / "downloads" / "aimon", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    if (GUIDE / "404.html").exists():
        shutil.copy2(GUIDE / "404.html", OUT / "404.html")  # MkDocs uses absolute asset URLs, so it works at the root

    stubs = 0
    for page in sorted(GUIDE.rglob("index.html")):
        rel = page.parent.relative_to(GUIDE)
        if rel == Path("."):
            continue
        dest = OUT / rel / "index.html"
        if dest.exists():
            continue
        depth = len(rel.parts)
        href = "../" * depth + "guide/" + rel.as_posix() + "/"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(STUB.format(href=html.escape(href), js=repr(href)), encoding="utf-8")
        stubs += 1
    for old, new in MOVED.items():
        if not (GUIDE / new / "index.html").exists():
            print(f"MOVED target {new}/ is not a guide page", file=sys.stderr)
            return 1
        for base, depth in ((OUT / "guide", 1), (OUT, 0)):
            dest = base / old / "index.html"
            if dest.exists():
                continue
            href = "../" * (len(Path(old).parts) + depth) + "guide/" + new + "/"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(STUB.format(href=html.escape(href), js=repr(href)), encoding="utf-8")
            stubs += 1
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    files = sum(1 for _ in OUT.rglob("*") if _.is_file())
    print(f"Assembled {OUT.relative_to(ROOT)}/: explorer at the root, guide under guide/, {stubs} redirect stubs, {files} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
