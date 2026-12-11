# OWASP AI Security — Visual Guide

A visual, browsable guide to the OWASP GenAI Security Project's guidance:
the **LLM Top 10** (2023, 2025, 2026), the **Agentic AI Top 10**, the agentic
threat taxonomy (T1–T17), the **OWASP MCP Top 10** and MCP security guides,
**AI data security** (DSGAI), governance, incident response and red teaming.

The content is extracted from the official PDF reports (and, for the MCP
Top 10, from the project's Markdown pages on GitHub) and turned into an
[MkDocs Material](https://squidfunk.github.io/mkdocs-material/) site that is
published with GitHub Pages:

**https://akashtalole.github.io/AI-OWASP/**

What the site has:

- A page for every Top 10 entry (71 risks) with its description, attack
  scenarios, mitigations (tiered where the report tiers them) and links to
  related risks in the other lists. MCP Top 10 entries also have an
  "Am I vulnerable?" checklist, detection signals and response steps.
- A digest of every chapter in the 23 PDF reports, with chapter maps, checklists and
  a direct link to the PDF page each section came from.
- Diagrams and cross-references: the OWASP GenAI landscape, a "which guidance
  do I need?" flowchart, how the LLM Top 10 changed from 2023 to 2026, an
  ASI ↔ LLM ↔ T1–T17 ↔ DSGAI crosswalk, an agentic incident timeline, and a
  one-page cheat sheet of all the lists.

## How it works

```
sources/catalog.yml ──► fetch_reports.py ──► pdfs/*.pdf, repos/<id>/ (Markdown)
                                               │
                         extract_data.py (pdf_blocks.py / md_source.py)
                                               ▼
                                          data/*.yml ──► build_site.py ──► docs/**/*.md ──► mkdocs build ──► site/
```

| Path | What it is |
| --- | --- |
| `sources/catalog.yml` | The reports (title, version, date, PDF URL, ID pattern), the areas they belong to, the LLM Top 10 evolution links and related OWASP projects. Edit this to add a report. |
| `scripts/fetch_reports.py` | Downloads the PDFs listed in the catalog into `pdfs/` and shallow-clones Markdown projects into `repos/` (neither is committed). |
| `scripts/pdf_blocks.py` | Font-aware PDF reader: drops hidden watermark text, running headers and footers, and turns lines into headings, paragraphs and bullets. |
| `scripts/md_source.py` | Reader for OWASP projects published as Markdown (the MCP Top 10): splits each entry page into sections and normalises its lists. |
| `scripts/extract_data.py` | Turns each PDF into `data/<report>.yml`: Top 10 entries split into their sections, chapter digests, and the tables (T1–T17 taxonomy, ASI mapping matrix, incidents tracker, checklists). |
| `data/*.yml` | The extracted data, one file per report (committed, so the site builds without downloading anything). |
| `scripts/build_site.py` | Generates the Markdown pages under `docs/` and the `nav` section of `mkdocs.yml` from `data/` and the catalog. |
| `docs/about.md`, `docs/assets/` | Hand-written page and styling; everything else in `docs/` is generated. |

More detail on the extraction and its limits is on the site's
[About page](https://akashtalole.github.io/AI-OWASP/about/).

## Run it locally

```bash
pip install -r requirements.txt

# Optional: re-download the reports and re-extract the data
python scripts/fetch_reports.py          # --only <report-id>, --force
python scripts/extract_data.py           # --only <report-id>

# Generate the pages and preview the site
python scripts/build_site.py
mkdocs serve                             # http://127.0.0.1:8000
```

`mkdocs build --strict` should finish with no warnings.

## Publishing to GitHub Pages

`.github/workflows/deploy.yml` builds and deploys the site on every push to
`main`, and can be run by hand from the Actions tab. Running it by hand with
**refresh_reports** ticked downloads the PDFs again and re-runs the
extraction before building.

One-time setup: in the repository's **Settings → Pages**, set **Source** to
**GitHub Actions**.

## License and attribution

- The OWASP GenAI Security Project reports and the OWASP MCP Top 10, and the
  text and data extracted from them in `data/` and on the site, are licensed under
  [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Every page
  credits its source report and links to the original PDF.
- The code in this repository (`scripts/`, site configuration and styling) is
  under the [MIT License](LICENSE).

This is an unofficial guide and is not affiliated with or endorsed by OWASP.
The original reports at [genai.owasp.org](https://genai.owasp.org/) and the
[OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10?tab=top10) project are
the authoritative sources. The mapping from MCP risks to the other lists and
the MCP zone map are this guide's own editorial additions.
