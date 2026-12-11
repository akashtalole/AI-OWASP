---
title: How this guide is built
description: The open pipeline that turns the OWASP GenAI PDF reports into this site.
---

# :material-cog-transfer-outline: How this guide is built

This site is **generated from the official OWASP GenAI Security Project PDF reports**. Nothing in the
risk pages is retyped by hand: a small Python pipeline downloads each report, reads the text with its
font information, rebuilds the document structure and renders it as Markdown for
[Material for MkDocs](https://squidfunk.github.io/mkdocs-material/).

```mermaid
flowchart LR
  C[("sources/catalog.yml<br/>report list")] --> F["fetch_reports.py<br/>download PDFs"]
  F --> P["pdf_blocks.py<br/>font-aware text blocks"]
  P --> X["extract_data.py<br/>risks, sections, tables"]
  X --> D[("data/*.yml<br/>structured data")]
  D --> B["build_site.py<br/>Markdown + diagrams"]
  B --> M["mkdocs build"]
  M --> G(["GitHub Pages"])
  style D fill:#e7f5ff,stroke:#1c7ed6
  style G fill:#7048e8,color:#fff,stroke:none
```

## What the extractor does

| Step | Technique |
|---|---|
| Clean text | Per-character font data from `pdfplumber`; invisible (white) watermark text, running headers/footers and page numbers are dropped. |
| Structure | Headings are recognised by font size and weight; bullets by glyph; list items by numbering or by "short last line" layout cues. |
| Top 10 lists | Entries are split on their identifiers (`LLM01:2025`, `ASI01`, `DSGAI01` …) and divided into *Description, Common Examples, Mitigations (incl. tiers), Attack Scenarios, CVEs, References*. |
| Guides | Chapters are digested into a summary, key points (with bold labels) and collapsible sub-sections; checklists become tick-box lists. |
| Tables | `pdfplumber`'s table finder recovers the agentic threat taxonomy (T1–T17), the ASI mapping matrix and the incident tracker. |
| Cross-links | Every risk identifier mentioned in the text is linked to its page, which powers the [crosswalk](crosswalk.md). |

## Run it yourself

```bash
pip install -r requirements.txt
python scripts/fetch_reports.py      # download PDFs into ./pdfs
python scripts/extract_data.py       # PDFs -> data/*.yml
python scripts/build_site.py         # data -> docs/*.md
mkdocs serve                         # preview on http://127.0.0.1:8000
```

To add a new report, append it to `sources/catalog.yml` (use `kind: top10` and an `id_pattern` for
ranked lists, `kind: guide` for everything else) and run the three scripts again.

## Limitations

* Figures, diagrams and complex multi-column tables in the PDFs are not reproduced — follow the
  page links to the original.
* Automatic extraction can merge or split the odd list item. The structured data in `data/` is
  plain YAML, so corrections are easy to review.
* This is an **unofficial** companion. The authoritative text is always the report published at
  [genai.owasp.org](https://genai.owasp.org/).

## License

The extracted report content is © OWASP Foundation contributors and is redistributed under
[Creative Commons Attribution-ShareAlike 4.0](https://creativecommons.org/licenses/by-sa/4.0/);
every page links back to its source report. The pipeline code in this repository is MIT licensed.
