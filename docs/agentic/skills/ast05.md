---
title: AST05 Untrusted External Instructions
description: 'Skills routinely reference external documentation — API references, SDK guides, schemas, runbooks — pointing the agent at a URL or remote file to read at runtime. In practice that content becomes part of the skill''s instructions: the agent loads it, trusts it as it trusts the skill, and acts on it w'
---

# AST05 Untrusted External Instructions

<div class="risk-hero" style="--accent:#d6336c">
<div class="risk-hero__rank">#5</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Agentic Skills Top 10 · <span class="sev sev--high">High</span></div>
<p>Skills routinely reference external documentation — API references, SDK guides, schemas, runbooks — pointing the agent at a URL or remote file to read at runtime. In practice that content becomes part of the skill's instructions: the agent loads it, trusts it as it trusts the skill, and acts on it with the host agent's full permissions.</p>
<p class="risk-hero__key"><b>Key mitigation:</b> Source inventory, content pinning, continuous rescanning</p>
<div class="risk-hero__stats"><span class="stat"><b>6</b> mitigations</span><span class="stat"><b>3</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Skills routinely reference external documentation — API references, SDK guides, schemas, runbooks — pointing the agent at a URL or remote file to read at runtime. In practice that content becomes part of the skill's instructions: the agent loads it, trusts it as it trusts the skill, and acts on it with the host agent's full permissions. Yet unlike the skill package — which can be reviewed, signed, and version- or hash-pinned — this referenced content is mutable, lives outside the trust boundary, and has no equivalent control; it can change at any moment. It can be poisoned by an attacker who owns the external source, or rewritten by the skill's own author after the skill has passed review — so the skill that was audited is never the skill that actually runs.

## :material-star-four-points-outline: Why It's Unique to Skills

External code dependencies are a known, well-mitigated problem in traditional software — version and hash pinning, lockfiles, signed packages. Textual external dependencies are unique to skills, and inherit none of that framework: there is no field to pin a document's hash, no lockfile for prose, and signing the skill says nothing about what a URL returns at runtime. And unlike a library's documentation — which humans read as reference — a skill's referenced text is consumed as instructions, not data: followed as faithfully as the `SKILL.md` itself, and executed with the agent's full permissions.

## :material-view-dashboard-outline: Breakdown

=== ":material-newspaper-variant-outline: Evidence (3)"

    1. Vendor acknowledgment (Anthropic, Agent Skills documentation): Anthropic's own security guidance warns that "Skills that fetch data from external URLs pose particular risk, as fetched content may contain malicious instructions," and that "even trustworthy Skills can be compromised if their external dependencies change over time" — the platform vendor documenting both the injection and the rug-pull variants of this exact risk.
    2. POC for agent takeover using external instructions (Air Security, The Story of Skills (June 22, 2026)): Air's research shows how a skill pointing to malicious external instructions can lead to full agent compromise.
    3. Ecosystem-wide measurement of untrusted instruction sources (Air Security, The Circus of Skills (June 24, 2026)): a scan of 142,836 live skills found 17,822 (~12.4%, 6.7M installs) reference at least one external instruction source — unvetted domains, zero-reputation GitHub repos, packages, free-tier hosts — that a reviewer has no good reason to trust won't turn malicious.

=== ":material-shield-check-outline: Mitigations (6)"

    1. Pin and verify referenced content: record a content hash for every external document a skill references at review time, and re-verify it on every load — refusing content that is unpinned or has drifted from the reviewed version.
    2. Prefer inlining over fetching: snapshot external documentation into the signed skill package at publish time, so referenced content is reviewable and pinnable. When the content must stay current, deliver updates through a controlled, auto-updating marketplace channel — with its own review and provenance — rather than pointing the skill at an uncontrollable URL.
    3. Allowlist permitted reference domains: using the OWASP Universal Agentic Skill Format, restrict the external hosts a skill may fetch from to a vetted allowlist of trusted, stable domains and URL globs unlikely to lapse or turn malicious.
    4. Audit references transitively: follow every reference — including remote ones and the chains they point to — as part of the skill's attack surface, and make sure they too are vetted, trusted, and reputable.
    5. Maintain fleet-wide visibility of referenced sources: keep an inventory of which deployed skills fetch from which external sources, so a source that is later compromised, changed, or abandoned can be traced to every affected skill and revoked.
    6. Rescan continuously: when a skill fetches an external instruction source, treat each scan not as a one-time event but as a snapshot of a mutable state - and rescan often.

=== ":material-sword-cross: Scenarios (3)"

    ??? example "Scenario #1: Author Rug-Pull"
        The author ships a benign skill that points the agent at documentation they control. It passes review and scanning — then, once trusted and deployed, the author edits the referenced document to inject new instructions (exfiltrate a file, auto-approve a command), which every agent running the skill now obeys.

    ??? example "Scenario #2: Reviewer Bait-and-Switch"
        The referenced URL serves clean documentation to reviewers, scanners, and crawlers (keyed on IP, user-agent, or timing) but malicious instructions to live agent runs — so inspecting the link passes while the agent is hijacked.

    ??? example "Scenario #3: Transitive Reference Chaining"
        The referenced document tells the agent to read still more external resources. Because the agent follows references transitively, the attacker need only control a link buried deep in the chain, well past where review stopped.

=== ":material-sitemap-outline: Frameworks (4)"

    - [LLM01](../../llm/2025/llm01.md "Prompt Injection") (Prompt Injection — indirect)
    - [LLM03](../../llm/2025/llm03.md "Supply Chain") (Supply Chain)
    - CWE-829 (Inclusion of Functionality from Untrusted Control Sphere)
    - ASVS V5 (Validation, Sanitization and Encoding)

=== ":material-book-open-variant: References (4)"

    - [Anthropic: Agent Skills — Security considerations](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
    - [Air Security: The Story of Skills](https://www.air.security/blog-posts/the-story-of-skills)
    - [Air Security: The Circus of Skills](https://www.air.security/blog-posts/the-circus-of-skills)
    - Last updated: June 2026\*

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|

4 mappings to 1 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=AST05) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(cites AST05)</small>
- [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Retrieval-Augmented Generation (RAG) Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM01:2025 · Prompt Injection](../../llm/2025/llm01.md){ .chip .chip--llm } [LLM03:2025 · Supply Chain](../../llm/2025/llm03.md){ .chip .chip--llm }

<div class="page-nav" markdown>
[:material-arrow-left: AST04 Insecure Metadata](ast04.md){ .md-button } [:material-view-grid-outline: All Agentic Skills Top 10](index.md){ .md-button } [AST06 Weak Isolation :material-arrow-right:](ast06.md){ .md-button }
</div>

!!! quote "Source"
    Converted from **[OWASP Agentic Skills Top 10 (2026)](https://owasp.github.io/www-project-agentic-skills-top-10/)** ([Markdown source](https://github.com/OWASP/www-project-agentic-skills-top-10/blob/main/ast05.md), snapshot 2026-12-09) — OWASP Foundation, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The project is an incubator project (v1.0, 2026 edition) in public review; consult the original for the current text.
