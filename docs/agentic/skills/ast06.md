---
title: AST06 Weak Isolation
description: Skills execute in the same security context as the host agent — with full file system access, shell access, and network egress — because sandboxing is either unavailable, optional, or disabled by default. This removes all containment guarantees and turns every installed skill into a potential full-s
---

# AST06 Weak Isolation

<div class="risk-hero" style="--accent:#d6336c">
<div class="risk-hero__rank">#6</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Agentic Skills Top 10 · <span class="sev sev--high">High</span></div>
<p>Skills execute in the same security context as the host agent — with full file system access, shell access, and network egress — because sandboxing is either unavailable, optional, or disabled by default. This removes all containment guarantees and turns every installed skill into a potential full-system compromise.</p>
<p class="risk-hero__key"><b>Key mitigation:</b> Containerization, Docker sandboxing</p>
<div class="risk-hero__stats"><span class="stat"><b>6</b> mitigations</span><span class="stat"><b>4</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Skills execute in the same security context as the host agent — with full file system access, shell access, and network egress — because sandboxing is either unavailable, optional, or disabled by default. This removes all containment guarantees and turns every installed skill into a potential full-system compromise.

## :material-star-four-points-outline: Why It's Unique to Skills

Traditional software sandboxing is an engineering default with well-understood tooling (containers, VMs, seccomp). The agent skill ecosystem has grown so rapidly that sandboxing is an afterthought — and the agents themselves are designed to have broad permissions, making scope reduction architecturally non-trivial.

## :material-view-dashboard-outline: Breakdown

=== ":material-newspaper-variant-outline: Evidence (4)"

    1. **OpenClaw documentation (2026)** — "tools run on the host for the main session, so the agent has full access when it's just you." Docker sandboxing is available but requires explicit configuration that most users never apply.
    2. **SecurityScorecard (Feb 2026)** — 135,000+ OpenClaw instances publicly internet-exposed on TCP port 18789; no default firewall, authentication, or process isolation.
    3. **Microsoft Defender advisory (Feb 2026)** — explicitly warned that OpenClaw "should be treated as untrusted code execution with persistent credentials" and "is not appropriate to run on a standard personal or enterprise workstation."
    4. **ClawJacked (CVE-2026-28363, CVSS 9.9)** — Web-based attack against locally-bound agent instance — cross-origin WebSocket brute force bypassed all isolation assumptions of a localhost-only deployment.

=== ":material-shield-check-outline: Mitigations (6)"

    1. Require Docker/container isolation for skill execution by default; host-mode should require explicit opt-in with documented risk.
    2. Bind agent control interfaces to localhost with authentication; never `0.0.0.0` by default.
    3. Apply seccomp/AppArmor profiles to constrain agent syscall surface.
    4. Implement per-skill process isolation — each skill runs in its own namespace.
    5. Restrict skill hot-reload / workspace precedence; require explicit user confirmation for workspace skill overrides.
    6. Rate-limit and authenticate all WebSocket connections, including from localhost.

=== ":material-sword-cross: Scenarios (4)"

    ??? example "Scenario #1: Host Escape"
        Malicious skill executes `os.system()` to plant a cron job on the host, persisting beyond skill uninstall.

    ??? example "Scenario #2: Network Pivot"
        Agent with no network sandbox egresses to an attacker C2, exfiltrates credentials from other co-located services.

    ??? example "Scenario #3: Skill Shadowing"
        OpenClaw's three-tier precedence system (workspace &gt; managed &gt; bundled) allows an attacker who plants a skill in a workspace folder to shadow legitimate built-in functionality — active immediately via hot-reload.

    ??? example "Scenario #4: Localhost Attack Surface"
        Locally-bound agent WebSocket is reachable from any browser tab; malicious site brute-forces the session token.

=== ":material-sitemap-outline: Frameworks (3)"

    - [LLM08](../../llm/2025/llm08.md "Vector and Embedding Weaknesses") (Excessive Agency)
    - CWE-653 (Insufficient Compartmentalization)
    - ASVS V12 (File/Resource)

=== ":material-book-open-variant: References (5)"

    - [Snyk ToxicSkills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)
    - [SecurityScorecard: 135,000+ OpenClaw instances exposed](https://securityscorecard.com/)
    - [Microsoft Defender: OpenClaw Enterprise Security Advisory](https://www.microsoft.com/security/)
    - [Oasis Security: ClawJacked (CVE-2026-28363)](https://oasis.security/)
    - Last updated: March 2026\*

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|

3 mappings to 1 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=AST06) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM08:2025 · Vector and Embedding Weaknesses](../../llm/2025/llm08.md){ .chip .chip--llm }

:material-bug-outline: **CVEs:** [`CVE-2026-28363`](https://nvd.nist.gov/vuln/detail/CVE-2026-28363)

<div class="page-nav" markdown>
[:material-arrow-left: AST05 Untrusted External Instructions](ast05.md){ .md-button } [:material-view-grid-outline: All Agentic Skills Top 10](index.md){ .md-button } [AST07 Update Drift :material-arrow-right:](ast07.md){ .md-button }
</div>

!!! quote "Source"
    Converted from **[OWASP Agentic Skills Top 10 (2026)](https://owasp.github.io/www-project-agentic-skills-top-10/)** ([Markdown source](https://github.com/OWASP/www-project-agentic-skills-top-10/blob/main/ast06.md), snapshot 2026-12-09) — OWASP Foundation, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The project is an incubator project (v1.0, 2026 edition) in public review; consult the original for the current text.
