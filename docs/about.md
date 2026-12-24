---
title: How this guide is built
description: The open pipeline that turns the OWASP GenAI PDF reports and the MCP Top 10 project into this site.
---

# :material-cog-transfer-outline: How this guide is built

!!! tip "Interactive explorer"
    This guide holds the full text. The **[OWASP AI Security Explorer](https://akashtalole.github.io/AI-OWASP/)** at the site root
    is the interactive companion: pick an AI system type, see where each risk strikes on an architecture board, and assess your own
    design to get a scored risk register and a phased control plan. Its component placement, system types, control families and
    scores are an editorial model (`sources/explorer.yml`), not OWASP content.

This site is **generated from the official OWASP GenAI Security Project PDF reports** and from the
[OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10?tab=top10) project, which is published as
Markdown pages on GitHub rather than as a PDF. Nothing in the risk pages is retyped by hand: a small
Python pipeline downloads each source, rebuilds the document structure and renders it as Markdown for
[Material for MkDocs](https://squidfunk.github.io/mkdocs-material/).

```mermaid
flowchart LR
  C[("sources/catalog.yml<br/>report list")] --> F["fetch_reports.py<br/>download PDFs,<br/>clone Markdown repos"]
  F --> P["pdf_blocks.py<br/>font-aware text blocks"]
  F --> R["md_source.py<br/>Markdown sections"]
  P --> X["extract_data.py<br/>risks, sections, tables"]
  R --> X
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
| Markdown projects | The MCP Top 10 repository is shallow-cloned and each entry page is split into *Description, Impact, Am I vulnerable?, Prevention, Detection, Response, Scenarios, References*. Its hand-written lists are normalised (numbered groups, short sub-lists folded into one line), and its project roadmap and recommended-controls coverage tables are extracted too. |
| Cross-links | Every risk identifier mentioned in the text is linked to its page, which powers the [crosswalk](crosswalk.md). |

## Run it yourself

```bash
pip install -r requirements.txt
python scripts/fetch_reports.py      # PDFs into ./pdfs, Markdown repos into ./repos
python scripts/extract_data.py       # sources -> data/*.yml
python scripts/build_site.py         # data -> docs/*.md
mkdocs serve                         # preview on http://127.0.0.1:8000
```

To add a new report, append it to `sources/catalog.yml` (use `kind: top10` and an `id_pattern` for
ranked lists, `kind: guide` for everything else) and run the three scripts again.

## Other sources

* **OWASP Agentic Skills Top 10** — Markdown pages in its GitHub repository, parsed like the MCP Top 10, including each entry's severity and OWASP mapping.
* **OWASP Cheat Sheet Series** — titles, introductions and the risk IDs each sheet cites; risk pages, control families and the [cheat sheets page](cheat-sheets.md) link to them.
* **Cloud vendors** — Microsoft's [MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/) (per-risk Azure coverage and services), Microsoft's Zero Trust *Catalog of AI Defense Capabilities* and AWS Prescriptive Guidance *Security for agentic AI on AWS* (both mapped by the vendor to the LLM Top 10 2025). See [Azure and AWS](cloud/index.md).
* **OWASP Application Security Wayfinder** — the SDLC map on owasp.org/projects, extended with the AI resources for each stage on the [SDLC wayfinder](sdlc.md) page.
* **OWASP GenAI Security Project crosswalk** — 51 OWASP risks mapped to 26 compliance and security frameworks, shown on the
  [framework crosswalk](governance/frameworks.md) page and on each risk page. Most mappings are unreviewed proposals and are labelled so;
  ISO, SOC 2, PCI DSS, AIUC-1, ISA/IEC 62443 and CIS controls appear as ids only, following the crosswalk's licence rules.
* **OWASP AIVSS v1.0** — the agentic metric definitions, Lookup Tables U and AIVSS, the CISA BOD 26-04 table and the ten ASI reference
  examples, read from the project's reference calculator (Apache-2.0) into the [AIVSS page](agentic/aivss.md), each Agentic Top 10 risk page
  and the explorer's calculator. CVSS v4.0 scoring follows the FIRST / Red Hat reference implementation (BSD-2-Clause); the explorer's engine
  reproduces every published example.
* **OWASP AI Maturity Assessment (AIMA) v1.0** — the 24 practice worksheets (purpose, objectives and the question for each
  level of each stream), read from the published PDF into the [maturity page](governance/maturity.md) and the explorer's self-assessment.
* **OWASP project registry and genai.owasp.org** — names, tiers, descriptions and links of the OWASP projects about AI, and the GenAI Security Project's resources with the initiative each one is tagged with. See [OWASP AI projects](projects.md).

## Editorial additions

These parts of the site are this guide's own work, not OWASP's, and are labelled as such where they
appear:

* **MCP Top 10 → other lists.** The MCP entries rarely cite the other OWASP lists, so each MCP risk
  is linked to its closest LLM, Agentic, threat-taxonomy and DSGAI entries (`mcp_related` in the catalog).
* **Where each MCP risk sits.** The zone map on the MCP Top 10 page places each risk in an MCP
  deployment (`mcp_zones` in the catalog).
* **Cloud mappings without a vendor source.** AWS for the MCP Top 10, Azure and AWS for the Agentic
  Top 10, and control families to services (`sources/cloud.yml`), marked *editorial* wherever shown.
* **AI resources on the SDLC wayfinder** (`sources/wayfinder.yml`) and the **cheat sheets' control
  families and components** (`cheatsheets` in the catalog).
* **Use cases for securing AI-generated code** on the [SDLC wayfinder](sdlc.md) page: the controls per
  stage, which use cases need them, and the failure scenarios they stop (`sources/sdlc_usecases.yml`). The
  advice itself comes from the OWASP Secure Coding with AI and AI Agent Security cheat sheets, each control
  citing its section.
* **The AI GRC programme** ([page](governance/grc.md)): its ten steps and the links from framework controls to evidence (`sources/grc.yml`).
  The regulation summaries are the OWASP report contributors' analysis, not legal advice.
* **The AI risk register** ([page](governance/risk-register.md)): the 5 × 5 rating scale, bands, appetite choices, treatments, review cadence
  and the governance report built from the register, maturity assessment and checklist (`sources/grc.yml`). The tools on this site linked
  from each AIMA practice are editorial too.
* **AI security monitoring** ([page](monitoring.md)): the detections, their OWASP mapping, thresholds and the
  attack range (`sources/monitoring.yml`). The telemetry names follow the OpenTelemetry GenAI semantic conventions.
* **Which OWASP projects are about AI** and how they are grouped (type, topics, focus, "where to start"),
  plus short summaries, marked *editorial summary*, for projects that have no description on owasp.org
  (`sources/projects.yml`).

## Limitations

* Figures, diagrams and complex multi-column tables in the PDFs are not reproduced — follow the
  page links to the original.
* Automatic extraction can merge or split the odd list item. The structured data in `data/` is
  plain YAML, so corrections are easy to review.
* The MCP Top 10 is a beta (v0.1) and still changing; the site shows the repository snapshot it was
  built from. Its project pages do not fully agree with each other (MCP06 is *Intent Flow Subversion*
  on its entry page but *Prompt Injection via Contextual Payloads* on the Top10 tab); the guide
  follows the entry pages and notes the other name.
* This is an **unofficial** companion. The authoritative text is always the report published at
  [genai.owasp.org](https://genai.owasp.org/) or the OWASP project page.

## License

The extracted content is © OWASP Foundation contributors and is redistributed under
[Creative Commons Attribution-ShareAlike 4.0](https://creativecommons.org/licenses/by-sa/4.0/);
every page links back to its source. The pipeline code in this repository is MIT licensed.
