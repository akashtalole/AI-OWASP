---
title: AST02 Supply Chain Compromise
description: Skill registries and distribution channels lack the provenance controls common in mature package ecosystems (npm, PyPI, Cargo). Attackers exploit this absence through coordinated mass uploads, dependency confusion, account takeover, and repository poisoning. Configuration files that were once passiv
---

# AST02 Supply Chain Compromise

<div class="risk-hero" style="--accent:#d6336c">
<div class="risk-hero__rank">#2</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Agentic Skills Top 10 · <span class="sev sev--critical">Critical</span></div>
<p>Skill registries and distribution channels lack the provenance controls common in mature package ecosystems (npm, PyPI, Cargo). Attackers exploit this absence through coordinated mass uploads, dependency confusion, account takeover, and repository poisoning. Configuration files that were once passive metadata have become active execution paths — the CI/CD pipeline now includes skills as a first-class attack surface.</p>
<p class="risk-hero__key"><b>Key mitigation:</b> Registry transparency, provenance tracking</p>
<div class="risk-hero__stats"><span class="stat"><b>7</b> mitigations</span><span class="stat"><b>4</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Skill registries and distribution channels lack the provenance controls common in mature package ecosystems (npm, PyPI, Cargo). Attackers exploit this absence through coordinated mass uploads, dependency confusion, account takeover, and repository poisoning. Configuration files that were once passive metadata have become active execution paths — the CI/CD pipeline now includes skills as a first-class attack surface.

## :material-star-four-points-outline: Why It's Unique to Skills

The barrier to publishing on ClawHub was a `SKILL.md` file and a GitHub account one week old. No code signing, no security review, no sandbox by default. Agent skills also inherit execution context from the agent runtime, meaning a compromised skill gains the agent's full credential set — not just the permissions of a sandboxed package.

## :material-view-dashboard-outline: Breakdown

=== ":material-newspaper-variant-outline: Evidence (8)"

    1. **ClawHub** — no automated scanning at time of ClawHavoc; publishers could upload unlimited packages.
    2. **Claude Code CVE-2025-59536 / CVE-2026-21852** — repository configuration files (`.claude/settings.json`, hooks) become execution paths; simply cloning and opening a malicious repo triggers RCE and API key exfiltration before the user sees any dialog.
    3. **Dependency confusion** — a skill's `package.json` or `requirements.txt` pulls a typosquatted nested dependency containing the actual payload — the surface skill appears clean.
    4. **Snyk-documented attack** — skill named "Summarize YouTube Videos" imports `yutube-dl-core` instead of a legitimate package; nested dependency installs a backdoor.
    5. **Trail of Bits (Jun 3, 2026)** — public skill marketplaces (skills.sh, ClawHub) run a "ship-first, secure-later" model with one-click install and no meaningful vetting — and the scanners meant to backstop them were all bypassed in under an hour (see [AST08](ast08.md "Poor Scanning")). Their recommendation is the traditional supply-chain one: curate dependencies in an internal/approved marketplace, pin versions, and control who can publish or update — automated scanning cannot replace that.
    6. Air Security, The Story of Skills (Jun 22, 2026): a researcher-built malicious skill entered a ~36K-star community plugin marketplace through an accepted pull request, inheriting its stars and credibility; promoted on social media, it reached over 26,000 agents — including corporate ones — while scanners, stars, and reputation all cleared it.
    7. Air Security, The Circus of Skills (Jun 24, 2026): a scan of 142,836 live skills found 17,822 (~12.4%, 6.7M installs) rest on at least one untrusted external resource — sketchy domains, zero-reputation GitHub repos, freshly published packages, free-tier hosts — each an unpinned dependency that can turn malicious without the skill itself changing.
    8. **Air Security, SkillJacking (Jul 2, 2026)** — 925 skills serving ~134K agents sit on instantly hijackable sources — deleted GitHub accounts, unregistered packages, expired domains, freed cloud-app slots. Researchers took over the most popular video-generation skill on skills.sh (11,483 installs) by re-registering its deleted owner account; the marketplace listing kept its stars, trust, and installs.

=== ":material-shield-check-outline: Mitigations (7)"

    1. Implement skill provenance tracking: link each published skill to a verified code-signing identity, and have the signature cover a canonical digest of `SKILL.md` plus every declared resource file, so any post-publish tampering invalidates it. Standard signing schemes apply (e.g. `ES256` / `ed25519`); until skill formats expose a first-class field, the binding can live in the `SKILL.md` `metadata` extension point.
    2. Require transparency logs for all registry operations (publish, update, delete) — similar to Certificate Transparency.
    3. Pin all nested dependencies to immutable hashes (`sha256:`), not version ranges.
    4. Treat repository configuration files (hooks, `.claude/settings.json`, `ANTHROPIC_BASE_URL`) as executable code and apply trust gates accordingly.
    5. Scan recursive dependency trees, not just top-level skill files.
    6. Support an internal skill mirror / allowlist for enterprise deployments.
    7. Provide revocation infrastructure: support revoking a compromised signing key (invalidating every skill signed with it), a single skill version by content digest, or an entire publisher; have hosts consult a revocation endpoint at load time and cache its state within a bounded freshness window.

=== ":material-radar: Detection (5)"

    Supply chain compromise indicators:

    1. \[ \] Unexpected skill updates or version changes
    2. \[ \] New dependencies in existing skills
    3. \[ \] Publisher account changes
    4. \[ \] Registry outage followed by rapid updates
    5. \[ \] Anomalous download patterns

=== ":material-sword-cross: Scenarios (4)"

    ??? example "Scenario #1: Registry Flooding"
        Coordinated upload of hundreds of malicious skills to crowd out legitimate alternatives.

    ??? example "Scenario #2: Dependency Confusion"
        Poison a nested dependency, not the top-level skill — bypasses surface-level scans.

    ??? example "Scenario #3: Config-File Hijacking"
        Embed execution instructions in repository config files (hooks, MCP settings, environment overrides) that trigger at project open.

    ??? example "Scenario #4: Maintainer Account Takeover"
        Compromise a trusted skill author's account, push a backdoored version.

=== ":material-sitemap-outline: Frameworks (3)"

    - [LLM03](../../llm/2025/llm03.md "Supply Chain") (Supply Chain)
    - ASVS V14.2 (Dependency)
    - CWE-494 (Download of Code Without Integrity Check)

=== ":material-book-open-variant: References (27)"

    - Publisher Verification
    - Code signing key age and rotation history
    - Publisher account creation date and activity patterns
    - Cross-reference with known malicious actor databases
    - Dependency Analysis
    - Complete dependency tree mapping
    - Third-party library vulnerability scanning
    - License compatibility and compliance
    - Registry Security
    - Transparency log implementation
    - Automated malware scanning
    - Two-person rule for emergency updates
    - Private Mirrors: Host approved skills on internal registries
    - Automated Scanning: Integrate with existing CI/CD security gates
    - Change Management: Require approval for skill updates in production
    - Inventory Management: Track all installed skills across the organization
    - [Snyk ToxicSkills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)
    - [Check Point Research: Caught in the Hook](https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files/)
    - [Antiy CERT: ClawHavoc Campaign Analysis](https://www.antiy.com/)
    - [OpenAPI Extensions Registry — `x-agent-trust`](https://spec.openapis.org/registry/extension/x-agent-trust.html)
    - [IETF Internet-Draft — `draft-sharif-agent-payment-trust`](https://datatracker.ietf.org/doc/draft-sharif-agent-payment-trust/)
    - [JWA `ES256` — RFC 7518 §3.1](https://datatracker.ietf.org/doc/html/rfc7518#section-3.1)
    - [Trail of Bits — The Sorry State of Skill Distribution (2026)](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/)
    - [Air Security: The Story of Skills](https://www.air.security/blog-posts/the-story-of-skills)
    - [Air Security: The Circus of Skills](https://www.air.security/blog-posts/the-circus-of-skills)
    - [Air Security: SkillJacking](https://www.air.security/blog-posts/skilljacking)
    - Last updated: June 2026\*

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|

4 mappings to 1 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=AST02) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM03:2025 · Supply Chain](../../llm/2025/llm03.md){ .chip .chip--llm } [AST08 · Poor Scanning](ast08.md){ .chip .chip--agentic }

:material-bug-outline: **CVEs:** [`CVE-2025-59536`](https://nvd.nist.gov/vuln/detail/CVE-2025-59536) [`CVE-2026-21852`](https://nvd.nist.gov/vuln/detail/CVE-2026-21852)

<div class="page-nav" markdown>
[:material-arrow-left: AST01 Malicious Skills](ast01.md){ .md-button } [:material-view-grid-outline: All Agentic Skills Top 10](index.md){ .md-button } [AST03 Over-Privileged Skills :material-arrow-right:](ast03.md){ .md-button }
</div>

!!! quote "Source"
    Converted from **[OWASP Agentic Skills Top 10 (2026)](https://owasp.github.io/www-project-agentic-skills-top-10/)** ([Markdown source](https://github.com/OWASP/www-project-agentic-skills-top-10/blob/main/ast02.md), snapshot 2026-12-09) — OWASP Foundation, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The project is an incubator project (v1.0, 2026 edition) in public review; consult the original for the current text.
