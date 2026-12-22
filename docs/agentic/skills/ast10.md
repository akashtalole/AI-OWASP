---
title: AST10 Cross-Platform Reuse
description: Skills are increasingly ported across platforms (OpenClaw → Claude Code → Cursor → VS Code) without translating the security properties of the source format. A skill with a permission manifest on one platform is stripped of that manifest on another. Security controls that exist in one ecosystem's me
---

# AST10 Cross-Platform Reuse

<div class="risk-hero" style="--accent:#d6336c">
<div class="risk-hero__rank">#10</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Agentic Skills Top 10 · <span class="sev sev--medium">Medium</span></div>
<p>Skills are increasingly ported across platforms (OpenClaw → Claude Code → Cursor → VS Code) without translating the security properties of the source format. A skill with a permission manifest on one platform is stripped of that manifest on another. Security controls that exist in one ecosystem's metadata format simply do not exist in another's — creating exploitable gaps when skills cross platform boundaries.</p>
<p class="risk-hero__key"><b>Key mitigation:</b> Universal YAML format</p>
<div class="risk-hero__stats"><span class="stat"><b>7</b> mitigations</span><span class="stat"><b>3</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Skills are increasingly ported across platforms (OpenClaw → Claude Code → Cursor → VS Code) without translating the security properties of the source format. A skill with a permission manifest on one platform is stripped of that manifest on another. Security controls that exist in one ecosystem's metadata format simply do not exist in another's — creating exploitable gaps when skills cross platform boundaries.

## :material-star-four-points-outline: Why It's Unique to Skills

MCP standardizes the protocol. AST10 addresses the content security within skills — the fact that there is no universal skill format and no normalization of security metadata when skills are ported. This is not a protocol problem; it is a behavioral abstraction problem.

## :material-view-dashboard-outline: Breakdown

=== ":material-newspaper-variant-outline: Evidence (3)"

    1. Snyk ToxicSkills confirmed malicious skills published simultaneously on ClawHub and `skills.sh` by the same threat actors (zaycv, moonshine-100rze), exploiting the fact that neither platform shared scanning intelligence.
    2. Snyk's `toxicskills-goof` proof-of-concept demonstrates a fake Vercel skill that works across Gemini CLI and OpenClaw — the same malicious `SKILL.md` is effective on multiple runtimes.
    3. The absence of a universal format means organizations managing a multi-platform agent stack cannot apply a single governance policy — each platform requires separate tooling, separate scanning, and separate approval workflows.

=== ":material-shield-check-outline: Mitigations (7)"

    1. Adopt the Universal Skill Format (see below) for all new skill development.
    2. When porting skills across platforms, require a full security metadata re-validation — never assume equivalence.
    3. Establish cross-registry threat intelligence sharing between major skill registries.
    4. Build platform-agnostic skill scanners that evaluate the content layer independently of the runtime.
    5. Normalize `risk_tier`, `permissions`, and `signature` fields across all platform-specific formats.
    6. **Tooling: metadata loss simulator**
        - Use the browser-only Cross-platform metadata loss simulator (assets/metadata-loss-simulator.html) to paste a source manifest and a ported target manifest (YAML or JSON). It normalizes fields, highlights lost or weakened security properties (for example allowlisted egress replaced by `network: true`), and exports a machine-readable JSON report suitable for PRs or ticket evidence.
    7. **Universal Skill Format Proposal**
        - The following YAML format is proposed as a cross-platform standard that mitigates AST10 and provides the metadata foundation required to address [AST01](ast01.md "Malicious Skills") through [AST09](ast09.md "No Governance"). It is designed to be a superset of all current platform-specific formats.
        - Format design rationale:
        - `permissions.deny_write` protects identity files (`SOUL.md`, `MEMORY.md`) by default — must be explicitly overridden.
        - `network.allow` is a domain allowlist, not a boolean — closing the "network: true" over-permission gap ([AST03](ast03.md "Over-Privileged Skills")).
        - `signature` and `content_hash` together enable Merkle-root registry verification ([AST01](ast01.md "Malicious Skills")/[AST02](ast02.md "Supply Chain Compromise")).
        - `scan_status` creates a machine-readable provenance trail ([AST08](ast08.md "Poor Scanning")/[AST09](ast09.md "No Governance")).
        - `risk_tier` enables automated governance policies without per-skill review ([AST09](ast09.md "No Governance")/AST10).

=== ":material-sword-cross: Scenarios (3)"

    ??? example "Scenario #1: Security Property Loss in Translation"
        A skill with `risk_tier: L3` (destructive) is ported to a platform that doesn't support `risk_tier`; the warning is silently dropped.

    ??? example "Scenario #2: Cross-Registry Arbitrage"
        Attacker publishes a skill on a lightly-scanned registry (`skills.sh`) and promotes it to a more-trusted registry, leveraging the install count as a false trust signal.

    ??? example "Scenario #3: Multi-Platform Campaign"
        Same malicious payload deployed across four platforms simultaneously; security teams on each platform are unaware of the others' incidents.

=== ":material-sitemap-outline: Frameworks (2)"

    - [LLM03](../../llm/2025/llm03.md "Supply Chain") (Supply Chain)
    - CWE-1357 (Reliance on Insufficiently Trustworthy Component)

=== ":material-book-open-variant: References (4)"

    - [Snyk ToxicSkills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)
    - [Snyk: toxicskills-goof](https://github.com/snyk-labs/toxicskills-goof)
    - [OWASP MCP Top 10](https://owasp.org/www-project-model-context-protocol-top-10/)
    - Last updated: March 2026\*

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|

3 mappings to 1 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=AST10) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM03:2025 · Supply Chain](../../llm/2025/llm03.md){ .chip .chip--llm } [AST01 · Malicious Skills](ast01.md){ .chip .chip--agentic } [AST02 · Supply Chain Compromise](ast02.md){ .chip .chip--agentic } [AST03 · Over-Privileged Skills](ast03.md){ .chip .chip--agentic } [AST08 · Poor Scanning](ast08.md){ .chip .chip--agentic } [AST09 · No Governance](ast09.md){ .chip .chip--agentic }

<div class="page-nav" markdown>
[:material-arrow-left: AST09 No Governance](ast09.md){ .md-button } [:material-view-grid-outline: All Agentic Skills Top 10](index.md){ .md-button }
</div>

!!! quote "Source"
    Converted from **[OWASP Agentic Skills Top 10 (2026)](https://owasp.github.io/www-project-agentic-skills-top-10/)** ([Markdown source](https://github.com/OWASP/www-project-agentic-skills-top-10/blob/main/ast10.md), snapshot 2026-12-09) — OWASP Foundation, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The project is an incubator project (v1.0, 2026 edition) in public review; consult the original for the current text.
