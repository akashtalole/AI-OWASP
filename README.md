# OWASP AI Security — Explorer and Visual Guide

An interactive explorer and a visual, browsable guide to the OWASP GenAI Security Project's guidance:
the **LLM Top 10** (2023, 2025, 2026), the **Agentic AI Top 10**, the **Agentic Skills Top 10**,
the agentic threat taxonomy (T1–T17), the **OWASP MCP Top 10** and MCP security guides,
**AI data security** (DSGAI), governance, incident response and red teaming — linked to the
**OWASP Cheat Sheet Series**, the **OWASP SDLC Wayfinder**, and **Azure and AWS** controls.

The content is extracted from the official PDF reports (and, for the MCP
Top 10, from the project's Markdown pages on GitHub) and published with GitHub Pages:

- **Explorer** — https://akashtalole.github.io/AI-OWASP/ — a static web app in
  the style of [CloudAI Stack Selector](https://github.com/akashtalole/CloudAI-Stack-Selector):
  pick an AI system type, see where each OWASP risk strikes, assess your own design.
- **Guide** — https://akashtalole.github.io/AI-OWASP/guide/ — an
  [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) site with the full text of every risk and report.

## The explorer

| Page | What it does |
| --- | --- |
| **Scenarios** (`index.html`) | 13 AI system types (RAG chatbot, workflow agent, coding agent, MCP host and server, multi-agent, fine-tuning…) as cards with risk counts per list. Search, filter by pattern, switch lists. |
| **Board** (`board.html`) | An SVG architecture board: users → app → orchestration → models → tools & MCP → data → downstream, plus trust and supply-chain bands. Each component carries the OWASP risks that strike there. Click a risk to trace it, click a component for its risks and control families. Export SVG, PNG, JSON or a Markdown threat model. |
| **Assess** (`assess.html`) | A threat-model builder: set exposure, data sensitivity, autonomy and components; get a scored risk register, risk by list, a design → build → test → operate control plan built from the OWASP mitigations, and a checklist. Export Markdown, CSV or JSON. |
| **AIVSS** (`aivss.html`) | Score agentic AI vulnerabilities with OWASP AIVSS v1.0: CVSS v4.0 (vector or metric pickers, scored with the FIRST algorithm), the five agentic metrics (LC, CP, AP, RH, ES) with unknowns as ranges, the Effect Class ladder, Lookup Tables U and AIVSS with the cell that produced the score, CISA BOD 26-04 remediation timelines with the A2 overlay, the ten ASI reference examples, share links, Markdown and a hand-off to the GRC risk register. |
| **Catalog** (`catalog.html`) | All 108 risks and threats (LLM 2026/2025/2023, Agentic, Agentic Skills, T1–T17, MCP, Data, ML) with list, theme and component filters. |
| **Controls** (`controls.html`) | 17 control families × lists, each linked to the exact OWASP mitigation text that calls for it, with the OWASP cheat sheets for each family. |
| **Cloud** (`cloud.html`) | The OWASP MCP, LLM and Agentic Top 10 on Azure and AWS: Microsoft's MCP Azure Security Guide and Zero Trust AI defense catalog, AWS Prescriptive Guidance "Security for agentic AI", and editorial mappings where no vendor mapping exists (Foundry Agent Service, Bedrock AgentCore). |
| **SDLC** (`sdlc.html`) | OWASP's Application Security Wayfinder (projects mapped to the SDLC) with the OWASP AI resources for each stage. A second tab, **Secure AI-generated code**, follows code written by AI agents through every stage in six use cases (IDE assistant, autonomous PR agent, MCP servers and skills, CI/CD bots, vibe-coded apps, agent-written infrastructure): the controls for each stage with their OWASP sources, failure scenarios with real incidents and the stages that stop them, and a Markdown checklist export. |
| **Compare** (`compare.html`) | Theme × list matrix, and the LLM Top 10 lineage 2023 → 2025 → 2026. |
| **Library** (`library.html`) | Which document to read when, and every source with links to the guide and the original. |
| **Monitor** (`monitor.html`) | Design a security monitor for your own AI system: pick its components and 55 OWASP-mapped detections over LLM, agent, MCP and data-pipeline telemetry (prompt injection, data leakage, tool misuse, MCP rug pulls and unauthenticated servers, poisoned knowledge bases, ungrounded answers, text-to-SQL abuse, shadow AI, rubber-stamped approvals, runaway cost and more), write your own detections, see the OWASP risk coverage (every risk visible at runtime has a detection), replay 28 attacks on a simulated day of traffic, run it on your own logs or OpenTelemetry traces in the browser with alerts grouped into scored incidents and attack chains, and export a config, a standalone monitor page, a runbook and the `aimon.py` command-line runner. |
| **GRC** (`grc.html`) | Governance, risk and compliance for AI: a ten-step programme; an OWASP AI Maturity Assessment (AIMA) self-assessment of 24 practices with targets, gaps and the questions that close them; an AI risk register (5 × 5 likelihood and impact, inherent and residual heatmaps, appetite, treatment, owners, each risk linked to its controls, framework mappings and monitor detections); a governance report for leadership (Markdown or PDF) with a backup of all GRC data; the OWASP GenAI Security Project framework crosswalk (51 OWASP risks mapped to NIST AI RMF, ISO/IEC 42001, the EU AI Act, SOC 2, MITRE ATLAS and 20 more frameworks, with review status and CSV export); a heatmap of 22 regulations and standards by the obligations they put on agentic AI; the OWASP governance checklist as a tracker with owners, evidence and exports; and an audit evidence pack that links each framework control to monitor detections, control families and SDLC checks. |
| **Projects** (`projects.html`) | Every OWASP project about AI (60 of the 352 in the OWASP registry): Top 10 lists, standards, guides, tools, training labs and AI-powered AppSec tools, filterable by type, tier, topic and focus. A second tab lists the GenAI Security Project's initiatives and all its resources. |

Every view keeps its state in the URL, so a link reproduces the exact board or assessment.
Which components a risk touches, the system types, themes, control families and the planning
score are this project's **editorial model** (`sources/explorer.yml`), labelled as such in the
app; the risk text itself is OWASP's.

## The guide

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
- An [OWASP AI projects](https://akashtalole.github.io/AI-OWASP/guide/projects/) page:
  every AI-related OWASP project grouped by type, with "where to start" picks and
  the GenAI Security Project's initiatives and resources.

## How it works

```
sources/catalog.yml ──► fetch_reports.py ──► pdfs/*.pdf, repos/<id>/ (Markdown)
                                               │
                         extract_data.py (pdf_blocks.py / md_source.py)
                                               ▼
                                          data/*.yml ──► build_site.py ──► docs/**/*.md ──► mkdocs build ──► site/ ─┐
                                               │                                                                ├─► assemble_site.py ──► public/
                   sources/explorer.yml ──► build_explorer.py ──► explorer/js/data/owasp.js ──► explorer/ ──────┘
```

| Path | What it is |
| --- | --- |
| `sources/catalog.yml` | The reports (title, version, date, PDF URL, ID pattern), the areas they belong to, the LLM Top 10 evolution links and the ML Security Top 10 entries. Edit this to add a report. |
| `scripts/fetch_reports.py` | Downloads the PDFs listed in the catalog into `pdfs/` and shallow-clones Markdown projects into `repos/` (neither is committed). |
| `scripts/pdf_blocks.py` | Font-aware PDF reader: drops hidden watermark text, running headers and footers, and turns lines into headings, paragraphs and bullets. |
| `scripts/md_source.py` | Reader for OWASP projects published as Markdown (the MCP Top 10): splits each entry page into sections and normalises its lists. |
| `scripts/extract_data.py` | Turns each PDF into `data/<report>.yml`: Top 10 entries split into their sections, chapter digests, and the tables (T1–T17 taxonomy, ASI mapping matrix, incidents tracker, checklists). |
| `data/*.yml` | The extracted data, one file per report (committed, so the site builds without downloading anything). |
| `scripts/build_site.py` | Generates the Markdown pages under `docs/` and the `nav` section of `mkdocs.yml` from `data/` and the catalog. |
| `docs/about.md`, `docs/assets/` | Hand-written page and styling; everything else in `docs/` is generated. |
| `sources/cloud.yml` | Cloud sources, Azure and AWS service registries, and the editorial cloud mappings (AWS for the MCP Top 10, both clouds for the Agentic Top 10, control families to services). |
| `sources/wayfinder.yml` | The OWASP SDLC Wayfinder stages and projects, plus the AI resources placed at each stage. |
| `sources/monitoring.yml` | The monitor's event types (with their OpenTelemetry GenAI sources), detections as rules, tunable parameters, and the attack range. Every build replays the attacks into a simulated day and fails on a missed attack, a rule that never fires or an alert on normal traffic (`scripts/monitoring.py`). |
| `tools/aimon/` | `aimon.py`, the command-line runner for the same detections (CI, saved traces, live logs, webhooks), with example config and data. `scripts/check_monitor_parity.js` checks it agrees with the browser engine. |
| `sources/aivss.yml` | The AIVSS layer: links, the Effect Class ladder and the X-completion values (transcribed, checked against every reference example). `extract_extras.py` reads the reference calculator's metric definitions, lookup tables, BOD 26-04 table, CVSS v4.0 lookup and ASI examples into `data/aivss.yml` by parsing its source (nothing downloaded is executed). `explorer/js/aivss-engine.js` scores in the browser; `scripts/check_aivss.js` checks it reproduces all ten published examples. |
| `sources/grc.yml` | The GRC layer: crosswalk source and licence rule (restricted frameworks carry ids only), regulation areas and levels, checklist clean-up, the ten programme steps, the AIMA domains and the tools linked from each practice, and the risk register's scales. `extract_extras.py` writes `data/crosswalk.yml`, `data/regulations.yml` and `data/aima.yml` (from the AIMA PDF) from it. |
| `sources/sdlc_usecases.yml` | Use cases for securing AI-generated code: controls per SDLC stage (each citing its OWASP cheat sheet section and the risks it reduces), the use cases that need them, and failure scenarios with the controls that stop them. Checked against the risk data, reports, projects and incident tracker on every build. |
| `sources/projects.yml` | Which OWASP projects are about AI, their type, topics and focus, "where to start" picks, summaries for projects that have no description on owasp.org, and the GenAI initiatives. |
| `scripts/extract_extras.py` | Extracts the OWASP Cheat Sheet Series entries, the vendor mappings (Microsoft MCP Azure Security Guide, Microsoft Zero Trust AI defense catalog, AWS Prescriptive Guidance) and the OWASP AI projects (owasp.org project registry, genai.owasp.org resources) into `data/cheatsheets.yml`, `data/cloud.yml` and `data/projects.yml`. It also lists registry entries that mention AI but are not yet reviewed in `sources/projects.yml`. |
| `sources/explorer.yml` | The explorer's editorial model: components and lanes, the component and theme of every risk, the system types, and the control families (with the keyword patterns matched against the OWASP mitigation text). |
| `scripts/build_explorer.py` | Validates the editorial model against `data/` and writes `explorer/js/data/owasp.js`. Fails if a risk is unmapped or an id does not resolve. |
| `explorer/` | The static explorer app (HTML, CSS and vanilla JavaScript, no build step). `js/engine.js` holds the scoring heuristic. |
| `scripts/assemble_site.py` | Puts the explorer at the site root and the guide under `guide/`, with redirect stubs for the guide's old root URLs and for pages that moved. |

More detail on the extraction and its limits is on the site's
[About page](https://akashtalole.github.io/AI-OWASP/guide/about/).

## Run it locally

```bash
pip install -r requirements.txt

# Optional: re-download the reports and re-extract the data
python scripts/fetch_reports.py          # --only <report-id>, --force
python scripts/extract_data.py           # --only <report-id>
python scripts/extract_extras.py         # cheat sheets and cloud vendor mappings (--refresh)

# Generate the guide and preview it on its own
python scripts/build_site.py
mkdocs serve                             # http://127.0.0.1:8000/AI-OWASP/guide/

# Build everything the way GitHub Pages serves it
mkdocs build --strict
python scripts/build_explorer.py
python scripts/assemble_site.py
python3 -m http.server 8000 --directory public   # explorer at /, guide at /guide/
```

`mkdocs build --strict` should finish with no warnings, and `build_explorer.py`
with no model problems. After changing `sources/explorer.yml`, rerun
`build_explorer.py` and commit the regenerated `explorer/js/data/owasp.js`.

## Publishing to GitHub Pages

`.github/workflows/deploy.yml` builds the guide and the explorer, assembles them and deploys on every push to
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
- Cloud mappings quote short excerpts from Microsoft's MCP Azure Security Guide (MIT), Microsoft Learn
  (CC BY 4.0) and AWS Prescriptive Guidance (CC BY-SA 4.0), with links to the originals. Not affiliated
  with Microsoft or AWS.
- The code in this repository (`scripts/`, `explorer/`, site configuration and styling) is
  under the [MIT License](LICENSE). The explorer's look and structure follow
  [CloudAI Stack Selector](https://github.com/akashtalole/CloudAI-Stack-Selector) (Apache-2.0); its base stylesheet and board layout are adapted from that project.

This is an unofficial guide and is not affiliated with or endorsed by OWASP.
The original reports at [genai.owasp.org](https://genai.owasp.org/) and the
[OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10?tab=top10) project are
the authoritative sources. The explorer's editorial model, the mapping from MCP
risks to the other lists and the MCP zone map are this project's own additions,
not OWASP content; the planning scores are heuristics, not OWASP ratings.
