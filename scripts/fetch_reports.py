"""Download the OWASP GenAI PDF reports listed in sources/catalog.yml.

Usage:
    python scripts/fetch_reports.py            # download missing PDFs
    python scripts/fetch_reports.py --force    # re-download everything
    python scripts/fetch_reports.py --only llm-top10-2025 mcp-secure-server-dev

PDFs are stored in ./pdfs/<id>.pdf (git-ignored).
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import requests
import yaml

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "sources" / "catalog.yml"
PDF_DIR = ROOT / "pdfs"
USER_AGENT = "Mozilla/5.0 (compatible; owasp-ai-visual-guide/1.0)"


def load_catalog() -> dict:
    return yaml.safe_load(CATALOG.read_text(encoding="utf-8"))


def download(url: str, dest: Path, retries: int = 4) -> None:
    for attempt in range(1, retries + 1):
        try:
            with requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=180, stream=True) as r:
                r.raise_for_status()
                tmp = dest.with_suffix(".part")
                with tmp.open("wb") as fh:
                    for chunk in r.iter_content(chunk_size=1 << 16):
                        fh.write(chunk)
            head = tmp.read_bytes()[:5]
            if head != b"%PDF-":
                tmp.unlink(missing_ok=True)
                raise ValueError(f"{url} did not return a PDF")
            tmp.replace(dest)
            return
        except (requests.RequestException, ValueError) as exc:
            if attempt == retries:
                raise
            wait = 2 ** attempt
            print(f"  ! {exc} - retrying in {wait}s", file=sys.stderr)
            time.sleep(wait)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--force", action="store_true", help="re-download even if the PDF exists")
    ap.add_argument("--only", nargs="*", help="report ids to fetch")
    args = ap.parse_args()

    PDF_DIR.mkdir(exist_ok=True)
    reports = load_catalog()["reports"]
    if args.only:
        reports = [r for r in reports if r["id"] in set(args.only)]

    failures = 0
    for rep in reports:
        dest = PDF_DIR / f"{rep['id']}.pdf"
        if dest.exists() and not args.force:
            print(f"= {rep['id']} (cached)")
            continue
        print(f"> {rep['id']} <- {rep['pdf']}")
        try:
            download(rep["pdf"], dest)
            print(f"  {dest.stat().st_size / 1e6:.1f} MB")
        except Exception as exc:  # noqa: BLE001 - report and continue
            failures += 1
            print(f"  x failed: {exc}", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
