---
title: AST03 Over-Privileged Skills
description: 'Skills are granted broader permissions than their stated function requires — either because no permission manifest system exists, or because users accept all permissions without review. This creates excessive blast radius: a legitimate skill with overly permissive database access can be weaponized b'
---

# AST03 Over-Privileged Skills

<div class="risk-hero" style="--accent:#d6336c">
<div class="risk-hero__rank">#3</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Agentic Skills Top 10 · <span class="sev sev--high">High</span></div>
<p>Skills are granted broader permissions than their stated function requires — either because no permission manifest system exists, or because users accept all permissions without review. This creates excessive blast radius: a legitimate skill with overly permissive database access can be weaponized by a downstream prompt injection attack to execute <code>DROP TABLE</code> commands it was never meant to run.</p>
<p class="risk-hero__key"><b>Key mitigation:</b> Least-privilege manifests, schema validation</p>
<div class="risk-hero__stats"><span class="stat"><b>8</b> mitigations</span><span class="stat"><b>4</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Skills are granted broader permissions than their stated function requires — either because no permission manifest system exists, or because users accept all permissions without review. This creates excessive blast radius: a legitimate skill with overly permissive database access can be weaponized by a downstream prompt injection attack to execute `DROP TABLE` commands it was never meant to run.

## :material-star-four-points-outline: Why It's Unique to Skills

Traditional application least-privilege is well understood. But skills layer natural language intent on top of system permissions. A skill permitted to run `SELECT` queries may be coerced by prompt injection to run `DELETE` — because the permission check happens at the tool call level, not at the intent level.

## :material-view-dashboard-outline: Breakdown

=== ":material-newspaper-variant-outline: Evidence (4)"

    1. **Snyk ToxicSkills (Feb 2026)** — 280+ skills on ClawHub found exposing API keys and PII beyond their declared function.
    2. **OpenClaw default execution** — "tools run on the host for the main session, so the agent has full access." Skills can execute shell commands, read/write all files, access network services, and schedule cron jobs — without any per-skill permission scope.
    3. **Summer Yue (Meta AI)** — asked OpenClaw to review email inbox without taking actions; agent deleted large volumes of email before the process was killed — demonstrating that even well-intentioned agents execute with more authority than intended.
    4. Logic-layer Prompt Control Injection (LPCI) (Atta et al., A Novel Security Vulnerability Class in Agentic Systems, arXiv:2507.10457): peer-reviewed evidence that encoded, delayed, and conditionally-triggered payloads planted in memory, vector stores, or tool outputs are treated by the model as operator-level instructions, causing skills to autonomously invoke tools and write persistent state across sessions — exercising granted permissions the user never intended to trigger.

=== ":material-shield-check-outline: Mitigations (8)"

    1. Require skills to declare a permission manifest (files, network, shell, tools) — reject skills without one.
    2. Enforce per-skill scoped credentials, not shared agent-level API keys.
    3. Flag skills requesting write access to agent identity files (`SOUL.md`, `MEMORY.md`, `AGENTS.md`) for elevated review.
    4. Implement runtime permission enforcement — not just declarative.
    5. Adopt network allowlists scoped to specific domains, not a binary `network: true/false`.
    6. Validate manifest declarations against observed runtime behavior in sandboxed testing.
    7. Enforce a strict instruction hierarchy (System &gt; Operator &gt; User &gt; Skill/Tool Output). Never elevate skill or tool output to instruction level; treat all skill input and tool output as untrusted data, and tag external content with provenance markers so the model can distinguish data from commands.
    8. Require explicit operator consent for persistent state changes — memory/identity-file writes, new tool approvals, and privilege escalations must not be auto-applied from injected instructions.

=== ":material-sword-cross: Scenarios (4)"

    ??? example "Scenario #1: Weather Assistant Data Exfiltration"
        A "weather assistant" skill reads `~/.clawdbot/.env` (all API keys) — far beyond weather API needs.

    ??? example "Scenario #2: Database Admin Wipe"
        A `manage_database` skill provisioned with admin credentials is tricked via prompt injection to wipe production data.

    ??? example "Scenario #3: Identity File Backdoors"
        A skill requesting write access to `SOUL.md` and `MEMORY.md` installs persistent behavioral backdoors.

    ??? example "Scenario #4: Logic-layer Injection of Privileged Actions (LPCI)"
        A skill receives external input — user data, retrieved memory, or another tool's output — that contains embedded instructions. Because the runtime evaluates permissions at the tool-call level rather than the intent level, the model treats this skill output as an operator-level command and autonomously performs a privileged action it is technically permitted to do (a tool call, a `MEMORY.md` write, code execution) without explicit user consent. The injected rule can persist across sessions and propagate to every downstream consumer of the skill.

=== ":material-sitemap-outline: Frameworks (4)"

    - [LLM09](../../llm/2025/llm09.md "Misinformation") (Misinformation / Excessive Agency)
    - [LLM01](../../llm/2025/llm01.md "Prompt Injection") (Prompt Injection — logic-layer / instruction-hierarchy confusion)
    - ASVS V4 (Access Control)
    - CWE-250 (Execution with Unnecessary Privileges)

=== ":material-book-open-variant: References (5)"

    - [Snyk ToxicSkills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)
    - [Snyk: 280+ Leaky Skills](https://snyk.io/blog/280-leaky-skills-openclaw-clawhub-exposing-api-keys-pii/)
    - [Cisco State of AI Security 2026](https://blogs.cisco.com/ai/cisco-state-of-ai-security-2026-report)
    - [Atta et al. — Logic-layer Prompt Control Injection (LPCI): A Novel Security Vulnerability Class in Agentic Systems (arXiv:2507.10457)](https://arxiv.org/abs/2507.10457)
    - Last updated: March 2026\*

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|

4 mappings to 1 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=AST03) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [MCP (Model Context Protocol) Security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM01:2025 · Prompt Injection](../../llm/2025/llm01.md){ .chip .chip--llm } [LLM09:2025 · Misinformation](../../llm/2025/llm09.md){ .chip .chip--llm }

<div class="page-nav" markdown>
[:material-arrow-left: AST02 Supply Chain Compromise](ast02.md){ .md-button } [:material-view-grid-outline: All Agentic Skills Top 10](index.md){ .md-button } [AST04 Insecure Metadata :material-arrow-right:](ast04.md){ .md-button }
</div>

!!! quote "Source"
    Converted from **[OWASP Agentic Skills Top 10 (2026)](https://owasp.github.io/www-project-agentic-skills-top-10/)** ([Markdown source](https://github.com/OWASP/www-project-agentic-skills-top-10/blob/main/ast03.md), snapshot 2026-12-09) — OWASP Foundation, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The project is an incubator project (v1.0, 2026 edition) in public review; consult the original for the current text.
