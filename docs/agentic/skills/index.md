---
title: OWASP Agentic Skills Top 10 (2026)
description: Risks, threat models and secure-build guidance for autonomous, tool-using AI agents and multi-agent systems.
---

# OWASP Agentic Skills Top 10 (2026)

<div class="meta-row" style="--accent:#d6336c"><span class="pill">Agentic AI</span><span class="pill pill--ghost">v1.0</span><span class="pill pill--ghost">Published 2026-03-21</span><span class="pill pill--ghost">Snapshot 2026-12-09</span><span class="pill pill--ghost">6,371 words</span></div>

[:material-open-in-new: Project page](https://owasp.github.io/www-project-agentic-skills-top-10/){ .md-button .md-button--primary } [:material-github: Source on GitHub](https://github.com/OWASP/www-project-agentic-skills-top-10){ .md-button }

??? info "About the Agentic Skills Top 10"
    The OWASP Agentic Skills Top 10 ([AST10](ast10.md "Cross-Platform Reuse")) documents the 10 most critical security risks in agentic AI skills across all major AI agent platforms. Skills represent the execution layer that gives agents real-world impact: they define not just what resources agents can access, but how they orchestrate multi-step workflows autonomously. While significant attention has been devoted to securing large language models (LLMs) and the Model Context Protocol (MCP) tool layer, the intermediate behavior layer—embodied in agentic skills—has emerged as a particularly vulnerable and under-protected component of the AI agent ecosystem. This project exists to close that gap. Mental Model: MCP = how the model talks to tools; [AST10](ast10.md "Cross-Platform Reuse") = what those tools actually do.

## :material-view-grid-outline: The list at a glance

<div class="grid cards risk-grid" markdown>

-   <span class="rank" style="--accent:#d6336c">01</span> __[Malicious Skills](ast01.md)__

    <small class="risk-id">AST01</small>

    ---

    Attackers publish skills that appear legitimate but contain hidden malicious payloads — credential stealers, reverse shells, backdoors, or social engineering instructions embedded in `SKILL.md` prose sections.

-   <span class="rank" style="--accent:#d6336c">02</span> __[Supply Chain Compromise](ast02.md)__

    <small class="risk-id">AST02</small>

    ---

    Skill registries and distribution channels lack the provenance controls common in mature package ecosystems (npm, PyPI, Cargo).

-   <span class="rank" style="--accent:#d6336c">03</span> __[Over-Privileged Skills](ast03.md)__

    <small class="risk-id">AST03</small>

    ---

    Skills are granted broader permissions than their stated function requires — either because no permission manifest system exists, or because users accept all permissions without review.

-   <span class="rank" style="--accent:#d6336c">04</span> __[Insecure Metadata](ast04.md)__

    <small class="risk-id">AST04</small>

    ---

    A skill's metadata and definition files — `name`, `description`, `author`, `permissions`, `requires`, `risk_tier`, and the YAML/JSON/Markdown they are written in — are attacker-controlled inputs the loader reads with little or no…

-   <span class="rank" style="--accent:#d6336c">05</span> __[Untrusted External Instructions](ast05.md)__

    <small class="risk-id">AST05</small>

    ---

    Skills routinely reference external documentation — API references, SDK guides, schemas, runbooks — pointing the agent at a URL or remote file to read at runtime.

-   <span class="rank" style="--accent:#d6336c">06</span> __[Weak Isolation](ast06.md)__

    <small class="risk-id">AST06</small>

    ---

    Skills execute in the same security context as the host agent — with full file system access, shell access, and network egress — because sandboxing is either unavailable, optional, or disabled by default.

-   <span class="rank" style="--accent:#d6336c">07</span> __[Update Drift](ast07.md)__

    <small class="risk-id">AST07</small>

    ---

    Skills are installed and forgotten.

-   <span class="rank" style="--accent:#d6336c">08</span> __[Poor Scanning](ast08.md)__

    <small class="risk-id">AST08</small>

    ---

    Security scanning tools designed for traditional code are ineffective against agent skills, because skills blend natural language instructions with code in a way that defeats pattern-matching, regex filters, and signature-based…

-   <span class="rank" style="--accent:#d6336c">09</span> __[No Governance](ast09.md)__

    <small class="risk-id">AST09</small>

    ---

    Organizations deploying AI agents lack the inventories, policies, review processes, and audit trails needed to manage skills at enterprise scale.

-   <span class="rank" style="--accent:#d6336c">10</span> __[Cross-Platform Reuse](ast10.md)__

    <small class="risk-id">AST10</small>

    ---

    Skills are increasingly ported across platforms (OpenClaw → Claude Code → Cursor → VS Code) without translating the security properties of the source format.

</div>

## :material-chart-bar: Depth of guidance per risk

Number of items the source gives for each risk (bars are relative to the largest value in the column).

| # | Risk | Mitigations | Detection | Scenarios |
|---|---|---|---|---|
| 1 | [AST01 Malicious Skills](ast01.md) | <span class="bar-num">10</span><span class="bar"><span style="width:100%;background:#d6336c"></span></span> | <span class="bar-num">6</span><span class="bar"><span style="width:100%;background:#d6336c"></span></span> | <span class="bar-num">7</span><span class="bar"><span style="width:88%;background:#d6336c"></span></span> |
| 2 | [AST02 Supply Chain Compromise](ast02.md) | <span class="bar-num">7</span><span class="bar"><span style="width:70%;background:#d6336c"></span></span> | <span class="bar-num">5</span><span class="bar"><span style="width:83%;background:#d6336c"></span></span> | <span class="bar-num">4</span><span class="bar"><span style="width:50%;background:#d6336c"></span></span> |
| 3 | [AST03 Over-Privileged Skills](ast03.md) | <span class="bar-num">8</span><span class="bar"><span style="width:80%;background:#d6336c"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#d6336c"></span></span> | <span class="bar-num">4</span><span class="bar"><span style="width:50%;background:#d6336c"></span></span> |
| 4 | [AST04 Insecure Metadata](ast04.md) | <span class="bar-num">6</span><span class="bar"><span style="width:60%;background:#d6336c"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#d6336c"></span></span> | <span class="bar-num">8</span><span class="bar"><span style="width:100%;background:#d6336c"></span></span> |
| 5 | [AST05 Untrusted External Instructions](ast05.md) | <span class="bar-num">6</span><span class="bar"><span style="width:60%;background:#d6336c"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#d6336c"></span></span> | <span class="bar-num">3</span><span class="bar"><span style="width:38%;background:#d6336c"></span></span> |
| 6 | [AST06 Weak Isolation](ast06.md) | <span class="bar-num">6</span><span class="bar"><span style="width:60%;background:#d6336c"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#d6336c"></span></span> | <span class="bar-num">4</span><span class="bar"><span style="width:50%;background:#d6336c"></span></span> |
| 7 | [AST07 Update Drift](ast07.md) | <span class="bar-num">6</span><span class="bar"><span style="width:60%;background:#d6336c"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#d6336c"></span></span> | <span class="bar-num">4</span><span class="bar"><span style="width:50%;background:#d6336c"></span></span> |
| 8 | [AST08 Poor Scanning](ast08.md) | <span class="bar-num">8</span><span class="bar"><span style="width:80%;background:#d6336c"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#d6336c"></span></span> | <span class="bar-num">5</span><span class="bar"><span style="width:62%;background:#d6336c"></span></span> |
| 9 | [AST09 No Governance](ast09.md) | <span class="bar-num">6</span><span class="bar"><span style="width:60%;background:#d6336c"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#d6336c"></span></span> | <span class="bar-num">4</span><span class="bar"><span style="width:50%;background:#d6336c"></span></span> |
| 10 | [AST10 Cross-Platform Reuse](ast10.md) | <span class="bar-num">7</span><span class="bar"><span style="width:70%;background:#d6336c"></span></span> | <span class="bar-num">0</span><span class="bar"><span style="width:0%;background:#d6336c"></span></span> | <span class="bar-num">3</span><span class="bar"><span style="width:38%;background:#d6336c"></span></span> |

!!! quote "Source"
    Converted from **[OWASP Agentic Skills Top 10 (2026)](https://owasp.github.io/www-project-agentic-skills-top-10/)** ([Markdown source](https://github.com/OWASP/www-project-agentic-skills-top-10), snapshot 2026-12-09) — OWASP Foundation, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The project is an incubator project (v1.0, 2026 edition) in public review; consult the original for the current text.
