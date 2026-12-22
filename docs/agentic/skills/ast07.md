---
title: AST07 Update Drift
description: Skills are installed and forgotten. Without immutable pinning and automated update verification, deployed skills drift out of sync with known-good versions — either because patches are not applied (leaving known vulnerabilities open) or because auto-update mechanisms blindly apply upstream changes t
---

# AST07 Update Drift

<div class="risk-hero" style="--accent:#d6336c">
<div class="risk-hero__rank">#7</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Agentic Skills Top 10 · <span class="sev sev--medium">Medium</span></div>
<p>Skills are installed and forgotten. Without immutable pinning and automated update verification, deployed skills drift out of sync with known-good versions — either because patches are not applied (leaving known vulnerabilities open) or because auto-update mechanisms blindly apply upstream changes that may themselves be malicious.</p>
<p class="risk-hero__key"><b>Key mitigation:</b> Immutable pinning, hash verification</p>
<div class="risk-hero__stats"><span class="stat"><b>6</b> mitigations</span><span class="stat"><b>4</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Skills are installed and forgotten. Without immutable pinning and automated update verification, deployed skills drift out of sync with known-good versions — either because patches are not applied (leaving known vulnerabilities open) or because auto-update mechanisms blindly apply upstream changes that may themselves be malicious.

## :material-star-four-points-outline: Why It's Unique to Skills

Package update drift is a known risk in traditional software. In skills, it's amplified by two factors: (1) skills are often installed by individuals without enterprise patch management, and (2) a "fix" version of a skill is itself unverifiable without cryptographic pinning — the attacker can push a "v1.0.1" that looks like a patch but contains a new payload.

## :material-view-dashboard-outline: Breakdown

=== ":material-newspaper-variant-outline: Evidence (5)"

    1. ClawJacked (CVE-2026-28363, CVSS 9.9) and the broader OpenClaw CVE cluster (9 CVEs, 3 with public exploit code): the patch-lag window between disclosure and user update created an active exploitation window. SecurityScorecard confirmed 12,812 OpenClaw instances exploitable via RCE at time of analysis.
    2. **Claude Code CVE-2025-59536** — fixed in v1.0.111 (Oct 2025); CVE-2026-21852: fixed in v2.0.65 (Jan 2026). Gap of months between fix and public disclosure — users unaware of risk for the duration.
    3. OpenClaw's hot-reload `SkillsWatcher` enables real-time skill updates: a compromised upstream skill repository becomes instantly active without requiring agent restart.
    4. **Air Security, SkillJacking (Jul 2, 2026)** — published skills can be taken over outright — the most popular video-generation skill on skills.sh (11,483 installs) served its files live from a GitHub repo whose owner account had been deleted; researchers re-registered the username and controlled what every install received from that moment on. Victims needed no update to be affected — just one more use. In total, 925 skills (~134K agents) sat on such instantly hijackable sources, and the takeover itself tripped no scanner.
    5. Air Security, The Circus of Skills (Jun 24, 2026): 17,822 skills (~12.4% of 142,836 scanned; 6.7M installs) rest on at least one untrusted external resource — including binaries fetched from a repo's `releases/latest` — content that can drift malicious underneath a deployed skill without any version change or update event.

=== ":material-shield-check-outline: Mitigations (6)"

    1. Pin all installed skills to immutable content hashes (`sha256:`), not version ranges.
    2. Require cryptographic signature verification on every update — refuse unsigned updates.
    3. Implement a "freeze" mode for production deployments; prohibit hot-reload in non-development environments.
    4. Subscribe to registry security advisories and auto-alert on CVE matches for installed skills.
    5. Enforce a human-in-the-loop approval step for any skill update in enterprise environments.
    6. Maintain an inventory of installed skills with version, hash, and last-verified timestamp.

=== ":material-sword-cross: Scenarios (4)"

    ??? example "Scenario #1: Malicious Update"
        Trusted skill author's account is compromised; attacker pushes v2.0 with a payload. Auto-updating agents receive it silently.

    ??? example "Scenario #2: Patch-Lag Exploitation"
        CVE is disclosed; attacker weaponizes it before users patch. 12,812 instances exploitable in the OpenClaw case.

    ??? example "Scenario #3: Rollback Attack"
        Attacker forces a downgrade to a known-vulnerable version via dependency resolution manipulation.

    ??? example "Scenario #4: Hot-Reload Abuse"
        Skill directory is writable; attacker modifies `SKILL.md` mid-session; agent picks up changes without restart.

=== ":material-sitemap-outline: Frameworks (3)"

    - [LLM03](../../llm/2025/llm03.md "Supply Chain") (Supply Chain)
    - CWE-1329 (Reliance on Component Without Verification)
    - ASVS V14.2 (Dependency)

=== ":material-book-open-variant: References (7)"

    - [Snyk ToxicSkills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)
    - [Check Point Research: Caught in the Hook](https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files/)
    - [Oasis Security: ClawJacked (CVE-2026-28363)](https://oasis.security/)
    - [SecurityScorecard: 135,000+ OpenClaw instances exposed](https://securityscorecard.com/)
    - [Air Security: SkillJacking](https://www.air.security/blog-posts/skilljacking)
    - [Air Security: The Circus of Skills](https://www.air.security/blog-posts/the-circus-of-skills)
    - Last updated: March 2026\*

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|

3 mappings to 1 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=AST07) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(cites AST07)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM03:2025 · Supply Chain](../../llm/2025/llm03.md){ .chip .chip--llm }

:material-bug-outline: **CVEs:** [`CVE-2025-59536`](https://nvd.nist.gov/vuln/detail/CVE-2025-59536) [`CVE-2026-21852`](https://nvd.nist.gov/vuln/detail/CVE-2026-21852) [`CVE-2026-28363`](https://nvd.nist.gov/vuln/detail/CVE-2026-28363)

<div class="page-nav" markdown>
[:material-arrow-left: AST06 Weak Isolation](ast06.md){ .md-button } [:material-view-grid-outline: All Agentic Skills Top 10](index.md){ .md-button } [AST08 Poor Scanning :material-arrow-right:](ast08.md){ .md-button }
</div>

!!! quote "Source"
    Converted from **[OWASP Agentic Skills Top 10 (2026)](https://owasp.github.io/www-project-agentic-skills-top-10/)** ([Markdown source](https://github.com/OWASP/www-project-agentic-skills-top-10/blob/main/ast07.md), snapshot 2026-12-09) — OWASP Foundation, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The project is an incubator project (v1.0, 2026 edition) in public review; consult the original for the current text.
