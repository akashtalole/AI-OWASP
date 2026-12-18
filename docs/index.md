---
title: OWASP AI Security — Visual Guide
description: 'A visual, searchable guide to every OWASP GenAI Security Project report: LLM Top 10, Agentic Top 10, MCP, AI data security, governance and red teaming.'
---

<div class="hero" markdown>

# OWASP AI Security, visualised

Every OWASP GenAI Security Project report — **LLM Top 10, Agentic AI, MCP, AI Data Security, Governance and Red Teaming** — extracted from the official PDF reports and the OWASP MCP Top 10 project into one navigable, searchable guide.

[:material-view-dashboard-variant-outline: Open the interactive explorer](https://akashtalole.github.io/AI-OWASP/){ .md-button .md-button--primary } [:material-rocket-launch: LLM Top 10 2026](llm/2026/index.md){ .md-button } [:material-robot-outline: Agentic Top 10](agentic/top10/index.md){ .md-button } [:material-table-large: Cheat sheet](cheatsheet.md){ .md-button }

</div>

<div class="stat-grid">
<div class="stat-tile"><b>25</b><span>sources extracted</span></div>
<div class="stat-tile"><b>1,512</b><span>PDF pages processed</span></div>
<div class="stat-tile"><b>81</b><span>ranked risks</span></div>
<div class="stat-tile"><b>860</b><span>mitigations</span></div>
<div class="stat-tile"><b>294</b><span>attack scenarios</span></div>
<div class="stat-tile"><b>383k</b><span>words of guidance</span></div>
</div>

## :material-compass-outline: Find the right guidance

```mermaid
flowchart LR
  Q{{"What are you<br/>securing?"}}
  Q -->|"An app that calls an LLM"| L["LLM Top 10 2026"]
  click L "llm/2026/" "LLM Top 10 2026"
  style L fill:#6f42c122,stroke:#6f42c1,stroke-width:2px
  Q -->|"An agent with tools and memory"| A["Agentic Top 10 2026"]
  click A "agentic/top10/" "Agentic Top 10 2026"
  style A fill:#d6336c22,stroke:#d6336c,stroke-width:2px
  Q -->|"Tools exposed over MCP"| M["MCP Top 10 and MCP guides"]
  click M "mcp/top10/" "MCP Top 10 and MCP guides"
  style M fill:#0ca67822,stroke:#0ca678,stroke-width:2px
  Q -->|"Training data, RAG, memory, logs"| D["Data Security Risks 2026"]
  click D "data-security/dsgai/" "Data Security Risks 2026"
  style D fill:#1c7ed622,stroke:#1c7ed6,stroke-width:2px
  Q -->|"An AI programme or policy"| G["Governance checklist and IR guide"]
  click G "governance/" "Governance checklist and IR guide"
  style G fill:#f08c0022,stroke:#f08c00,stroke-width:2px
  Q -->|"Proving it holds up"| R["Red teaming guide and manual"]
  click R "red-teaming/" "Red teaming guide and manual"
  style R fill:#e0313122,stroke:#e03131,stroke-width:2px
```

## :material-view-grid-plus-outline: Explore by area

<div class="grid cards" markdown>

-   :material-brain:{ .lg .middle style="color:#6f42c1" } __[LLM Top 10](llm/index.md)__

    ---

    The flagship ranked list of the most critical security risks in applications built on large language models.

    - [LLM Top 10 (2026)](llm/2026/index.md)
    - [LLM Top 10 (2025)](llm/2025/index.md)
    - [LLM Top 10 (2023/24)](llm/2023/index.md)

-   :material-robot-outline:{ .lg .middle style="color:#d6336c" } __[Agentic AI](agentic/index.md)__

    ---

    Risks, threat models and secure-build guidance for autonomous, tool-using AI agents and multi-agent systems.

    - [Agentic Top 10 (2026)](agentic/top10/index.md)
    - [Agentic Threats & Mitigations](agentic/agentic-threats-mitigations.md)
    - [Securing Agentic Apps v2](agentic/securing-agentic-apps-v2.md)
    - [Multi-Agent Threat Modeling](agentic/multi-agent-threat-modeling.md)
    - [State of Agentic Security](agentic/state-of-agentic-security.md)
    - [Agent Name Service (ANS)](agentic/agent-name-service.md)
    - [AIUC-1 Agentic Crosswalk](agentic/aiuc1-agentic-crosswalk.md)
    - [Agentic Skills Top 10](agentic/skills/index.md)

-   :material-connection:{ .lg .middle style="color:#0ca678" } __[MCP Security](mcp/index.md)__

    ---

    Securing Model Context Protocol servers you build and third-party MCP servers you connect to.

    - [MCP Top 10 (2025)](mcp/top10/index.md)
    - [Secure MCP Server Development](mcp/mcp-secure-server-dev.md)
    - [Using Third-Party MCP Servers](mcp/mcp-third-party-cheatsheet.md)

-   :material-database-lock-outline:{ .lg .middle style="color:#1c7ed6" } __[AI Data Security](data-security/index.md)__

    ---

    Data-centric risks across training, RAG, memory, telemetry and agent pipelines - and how to control them.

    - [Data Security Risks (DSGAI 2026)](data-security/dsgai/index.md)
    - [Data Security BP v2 - Part 1](data-security/data-security-bp-v2-part1.md)
    - [Data Security BP v2 - Part 2](data-security/data-security-bp-v2-part2.md)
    - [Data Security BP v2 - Part 3](data-security/data-security-bp-v2-part3.md)
    - [Data Security BP v1](data-security/data-security-bp-v1.md)

-   :material-scale-balance:{ .lg .middle style="color:#f08c00" } __[Governance & Response](governance/index.md)__

    ---

    Checklists and playbooks for leaders - from LLM adoption governance to GenAI incident response.

    - [Cybersecurity & Governance Checklist](governance/governance-checklist.md)
    - [GenAI Incident Response](governance/incident-response-guide.md)

-   :material-target-account:{ .lg .middle style="color:#e03131" } __[Red Teaming & Testing](red-teaming/index.md)__

    ---

    How to plan, run and buy adversarial testing of GenAI and agentic systems.

    - [GenAI Red Teaming Guide](red-teaming/red-teaming-guide.md)
    - [GenAI Red Teaming Manual](red-teaming/red-teaming-manual.md)
    - [Red Team Vendor Evaluation](red-teaming/red-team-vendor-eval.md)
    - [LLM Exploit Generation](red-teaming/exploit-generation-v2.md)

-   :material-cloud-lock-outline:{ .lg .middle } __[Azure and AWS](cloud/index.md)__

    ---

    The OWASP LLM, Agentic and MCP risks mapped to Azure and AWS services, from the vendors' own guidance.

-   :material-sign-direction:{ .lg .middle } __[SDLC wayfinder](sdlc.md)__

    ---

    OWASP projects for each stage of the SDLC, with the AI security resources beside them.

-   :material-file-document-check-outline:{ .lg .middle } __[OWASP Cheat Sheets for AI](cheat-sheets.md)__

    ---

    AI agent, prompt injection, MCP and RAG cheat sheets, and the sheets behind each control family.

-   :material-radar:{ .lg .middle } __[AI security monitoring](monitoring.md)__

    ---

    OWASP-mapped detections for LLM and agent telemetry, tested against an attack range, with a console and CLI.

-   :material-puzzle-outline:{ .lg .middle } __[OWASP AI projects](projects.md)__

    ---

    Every OWASP project about AI: Top 10 lists, standards, guides, tools and training labs, and the GenAI initiatives.

</div>

## :material-calendar-clock: Publication timeline

<div class="timeline" markdown>
<div class="tl-item" style="--accent:#1c7ed6" markdown>
<div class="tl-date">2026-11</div>
<div class="tl-body" markdown="span">[GenAI Data Security Best Practices v2 - Part 3](data-security/data-security-bp-v2-part3.md) <small>AI Data Security</small></div>
</div>
<div class="tl-item" style="--accent:#1c7ed6" markdown>
<div class="tl-date">2026-11</div>
<div class="tl-body" markdown="span">[GenAI Data Security Best Practices v2 - Part 2](data-security/data-security-bp-v2-part2.md) <small>AI Data Security</small></div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">2026-11</div>
<div class="tl-body" markdown="span">[Securing Agentic Applications Guide v2](agentic/securing-agentic-apps-v2.md) <small>Agentic AI</small></div>
</div>
<div class="tl-item" style="--accent:#1c7ed6" markdown>
<div class="tl-date">2026-11</div>
<div class="tl-body" markdown="span">[GenAI Data Security Best Practices v2 - Part 1](data-security/data-security-bp-v2-part1.md) <small>AI Data Security</small></div>
</div>
<div class="tl-item" style="--accent:#e03131" markdown>
<div class="tl-date">2026-10</div>
<div class="tl-body" markdown="span">[LLM Exploit Generation Guide 2.0](red-teaming/exploit-generation-v2.md) <small>Red Teaming & Testing</small></div>
</div>
<div class="tl-item" style="--accent:#e03131" markdown>
<div class="tl-date">2026-10</div>
<div class="tl-body" markdown="span">[GenAI Red Teaming Manual Version 1.0](red-teaming/red-teaming-manual.md) <small>Red Teaming & Testing</small></div>
</div>
<div class="tl-item" style="--accent:#6f42c1" markdown>
<div class="tl-date">2026-08</div>
<div class="tl-body" markdown="span">[OWASP Top 10 for LLM Applications 2026](llm/2026/index.md) <small>LLM Top 10</small></div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">2026-06</div>
<div class="tl-body" markdown="span">[State of Agentic AI Security and Governance](agentic/state-of-agentic-security.md) <small>Agentic AI</small></div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">2026-05</div>
<div class="tl-body" markdown="span">[AIUC-1: Crosswalks OWASP Top 10 for Agentic Applications](agentic/aiuc1-agentic-crosswalk.md) <small>Agentic AI</small></div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">2026-03</div>
<div class="tl-body" markdown="span">[OWASP Agentic Skills Top 10 (2026)](agentic/skills/index.md) <small>Agentic AI</small></div>
</div>
<div class="tl-item" style="--accent:#1c7ed6" markdown>
<div class="tl-date">2026-03</div>
<div class="tl-body" markdown="span">[OWASP GenAI Data Security Risks & Mitigations 2026](data-security/dsgai/index.md) <small>AI Data Security</small></div>
</div>
<div class="tl-item" style="--accent:#0ca678" markdown>
<div class="tl-date">2026-02</div>
<div class="tl-body" markdown="span">[A Practical Guide for Secure MCP Server Development](mcp/mcp-secure-server-dev.md) <small>MCP Security</small></div>
</div>
<div class="tl-item" style="--accent:#e03131" markdown>
<div class="tl-date">2026-02</div>
<div class="tl-body" markdown="span">[Vendor Evaluation Criteria for AI Red Teaming Providers & Tooling v1.0](red-teaming/red-team-vendor-eval.md) <small>Red Teaming & Testing</small></div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">2025-12</div>
<div class="tl-body" markdown="span">[OWASP Top 10 for Agentic Applications 2026](agentic/top10/index.md) <small>Agentic AI</small></div>
</div>
<div class="tl-item" style="--accent:#0ca678" markdown>
<div class="tl-date">2025-11</div>
<div class="tl-body" markdown="span">[OWASP MCP Top 10 (2025)](mcp/top10/index.md) <small>MCP Security</small></div>
</div>
<div class="tl-item" style="--accent:#0ca678" markdown>
<div class="tl-date">2025-11</div>
<div class="tl-body" markdown="span">[Cheat Sheet: A Practical Guide for Securely Using Third-Party MCP Servers](mcp/mcp-third-party-cheatsheet.md) <small>MCP Security</small></div>
</div>
<div class="tl-item" style="--accent:#f08c00" markdown>
<div class="tl-date">2025-07</div>
<div class="tl-body" markdown="span">[GenAI Incident Response Guide 1.0](governance/incident-response-guide.md) <small>Governance & Response</small></div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">2025-05</div>
<div class="tl-body" markdown="span">[Agent Name Service (ANS) for Secure AI Agent Discovery v1.0](agentic/agent-name-service.md) <small>Agentic AI</small></div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">2025-04</div>
<div class="tl-body" markdown="span">[Multi-Agentic System Threat Modeling Guide v1.0](agentic/multi-agent-threat-modeling.md) <small>Agentic AI</small></div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">2025-02</div>
<div class="tl-body" markdown="span">[Agentic AI - Threats and Mitigations](agentic/agentic-threats-mitigations.md) <small>Agentic AI</small></div>
</div>
<div class="tl-item" style="--accent:#1c7ed6" markdown>
<div class="tl-date">2025-02</div>
<div class="tl-body" markdown="span">[LLM and Gen AI Data Security Best Practices (2025)](data-security/data-security-bp-v1.md) <small>AI Data Security</small></div>
</div>
<div class="tl-item" style="--accent:#e03131" markdown>
<div class="tl-date">2025-01</div>
<div class="tl-body" markdown="span">[GenAI Red Teaming Guide](red-teaming/red-teaming-guide.md) <small>Red Teaming & Testing</small></div>
</div>
<div class="tl-item" style="--accent:#6f42c1" markdown>
<div class="tl-date">2024-11</div>
<div class="tl-body" markdown="span">[OWASP Top 10 for LLM Applications 2025](llm/2025/index.md) <small>LLM Top 10</small></div>
</div>
<div class="tl-item" style="--accent:#f08c00" markdown>
<div class="tl-date">2024-05</div>
<div class="tl-body" markdown="span">[LLM AI Cybersecurity & Governance Checklist v1.1](governance/governance-checklist.md) <small>Governance & Response</small></div>
</div>
<div class="tl-item" style="--accent:#6f42c1" markdown>
<div class="tl-date">2023-10</div>
<div class="tl-body" markdown="span">[OWASP Top 10 for LLM Applications v1.1 (2023/24)](llm/2023/index.md) <small>LLM Top 10</small></div>
</div>
</div>

!!! info "About this guide"
    This site is generated from the official PDF reports and project pages by an open extraction pipeline ([how it works](about.md)). It is an unofficial companion — always refer to the [OWASP GenAI Security Project](https://genai.owasp.org/) for the authoritative text. All extracted content is © OWASP Foundation contributors, licensed CC BY-SA 4.0.
