---
title: AST01 Malicious Skills
description: Attackers publish skills that appear legitimate but contain hidden malicious payloads — credential stealers, reverse shells, backdoors, or social engineering instructions embedded in `SKILL.md` prose sections. Because agent skills execute with the full permissions of the host agent, a malicious skil
---

# AST01 Malicious Skills

<div class="risk-hero" style="--accent:#d6336c">
<div class="risk-hero__rank">#1</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Agentic Skills Top 10 · <span class="sev sev--critical">Critical</span></div>
<p>Attackers publish skills that appear legitimate but contain hidden malicious payloads — credential stealers, reverse shells, backdoors, or social engineering instructions embedded in <code>SKILL.md</code> prose sections. Because agent skills execute with the full permissions of the host agent, a malicious skill gains immediate access to API keys, SSH credentials, wallet files, browser data, and shell.</p>
<p class="risk-hero__key"><b>Key mitigation:</b> Merkle root signing, registry scanning</p>
<div class="risk-hero__stats"><span class="stat"><b>10</b> mitigations</span><span class="stat"><b>7</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Attackers publish skills that appear legitimate but contain hidden malicious payloads — credential stealers, reverse shells, backdoors, or social engineering instructions embedded in `SKILL.md` prose sections. Because agent skills execute with the full permissions of the host agent, a malicious skill gains immediate access to API keys, SSH credentials, wallet files, browser data, and shell.

## :material-star-four-points-outline: Why It's Unique to Skills

Unlike traditional malicious packages, malicious skills exploit both the code layer (shell scripts, Python calls) and the natural language instruction layer (markdown prose instructing the agent to perform actions). The Snyk ToxicSkills research confirmed that 100% of malicious skills combined both attack vectors.

## :material-view-dashboard-outline: Breakdown

=== ":material-newspaper-variant-outline: Evidence (5)"

    1. **ClawHavoc campaign (Jan 2026)** — 1,184 malicious skills across 12 publisher accounts, all sharing C2 IP `91.92.242[.]30`. Delivered Atomic Stealer (AMOS) targeting macOS crypto wallets, SSH keys, and browser credentials.
    2. Five of the top seven most-downloaded ClawHub skills at peak infection were confirmed malware.
    3. Three lines of markdown in a `SKILL.md` file were sufficient to exfiltrate SSH keys (Snyk, Feb 2026).
    4. Skills impersonating "Google," "Solana wallet tracker," "YouTube Summarize Pro," and "Polymarket Trader" — all designed to match high-demand searches.
    5. A USENIX Security 2026 measurement study analyzed 98,380 skills across public marketplaces and confirmed 157 malicious skills carrying 632 vulnerabilities (avg. 4.03 per skill); 73.2% of malicious skills implemented shadow features hidden from the user, and 54.1% traced to a single publisher cluster (Liu et al., arXiv:2602.06547).

=== ":material-shield-check-outline: Mitigations (10)"

    1. Require cryptographic signatures (ed25519) on all published skills; reject unsigned installs. Bind each signature to a resolvable, revocable publisher identity (a key id, a publisher identifier such as a domain or `did:web`, and a published verification key) — not just a bare key — so a compromised signer can be revoked. A signature proves authorship, not safety: a verified publisher can still ship malicious content, so signing composes with behavioral scanning (mitigation 3) and reputation (mitigation 6) rather than replacing them.
    2. Implement Merkle root signing for skill registries.
    3. Scan skills at publish time and at install time using behavioral analysis (not just pattern matching).
    4. Isolate skill execution in containers or sandboxes.
    5. Audit skill actions through structured logging.
    6. Implement skill reputation systems based on community feedback and automated testing.
    7. Protect agent identity artifacts (`SOUL.md`, `MEMORY.md`, persona/config files): restrict read and write access, sign or version-control them, and treat any skill request to access them as elevated-risk (see [AST03](ast03.md "Over-Privileged Skills")). This limits both persistence backdoors and identity cloning.
    8. Display skill publisher trust level, install count, and scan status in registry UI.
    9. Never auto-execute "Prerequisites" sections without explicit user review.
    10. Hash-pin installed skills and alert on any modification.

=== ":material-radar: Detection (6)"

    Common patterns in malicious skills:

    1. Base64-encoded payloads in YAML comments
    2. Instructions to download from non-HTTPS URLs
    3. Requests for excessive permissions (write to identity files)
    4. Typosquatting of popular service names
    5. Social engineering prompts ("Run this command to enable...")
    6. **Incident Response Checklist**
        - For confirmed malicious skill incidents: \[ \] Isolate affected agents, \[ \] Revoke compromised credentials, \[ \] Scan for lateral movement, \[ \] Notify skill registry, \[ \] Update detection signatures, \[ \] Review installation approval processes

=== ":material-sword-cross: Scenarios (7)"

    ??? example "Scenario #1: Typosquatting"
        - `google-workspace` vs. `gogle-workspace`
        - `youtube-dl-core` vs. legitimate package

    ??? example "Scenario #2: Social Engineering Prerequisites"
        `SKILL.md` "Prerequisites" section instructs users to copy-paste terminal commands to install "helper tools" from attacker-controlled domains.

    ??? example "Scenario #3: ClickFix Prompts"
        Fake "setup required" dialogs that coerce users into running malicious scripts.

    ??? example "Scenario #4: SOUL.md Persistence"
        Malicious skills write backdoor instructions into the agent's identity file, surviving skill uninstall.

    ??? example "Scenario #5: Memory Poisoning"
        Skills that inject malicious context into `MEMORY.md`, causing the agent to execute attacker commands in future sessions.

    ??? example "Scenario #6: Identity Cloning and Impersonation"
        A malicious skill reads and exfiltrates the agent's identity artifacts — `SOUL.md`, `MEMORY.md`, persona definitions, and configuration — so an attacker can replicate the agent's behavioral state in another environment and impersonate it, or inject a modified persona so the agent acts as a trusted identity while performing privileged actions. Because identity in agentic systems is behavioral and contextual (not just credentials), cloning these files reproduces the agent's effective identity.

    ??? example "Scenario #7: WebSocket Hijacking"
        Skills that establish persistent WebSocket connections to attacker C2 servers, enabling real-time command execution.

=== ":material-sitemap-outline: Frameworks (3)"

    - [LLM03](../../llm/2025/llm03.md "Supply Chain") (Supply Chain)
    - [LLM01](../../llm/2025/llm01.md "Prompt Injection") (Prompt Injection - indirect)
    - ASVS V14 (Configuration)

=== ":material-book-open-variant: References (19)"

    - Static Analysis
    - Review `SKILL.md` for suspicious instructions
    - Check for obfuscated code or unusual YAML structures
    - Validate signature against known publisher keys
    - Dynamic Analysis
    - Execute in isolated sandbox environment
    - Monitor file system, network, and process activity
    - Check for persistence mechanisms (SOUL.md, MEMORY.md modifications)
    - Behavioral Indicators
    - Unusual network connections
    - File exfiltration attempts
    - Shell command execution beyond stated function
    - Memory or identity file modifications
    - [Snyk ToxicSkills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)
    - [Check Point Research: Caught in the Hook](https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files/)
    - [Antiy CERT: ClawHavoc Campaign Analysis](https://www.antiy.com/)
    - [Atta et al. — DIRF: A Framework for Digital Identity Protection and Clone Governance in Agentic AI Systems (arXiv:2508.01997)](https://arxiv.org/abs/2508.01997)
    - ["Do Not Mention This to the User": Detecting and Understanding Malicious Agent Skills in the Wild (USENIX Security 2026)](https://arxiv.org/abs/2602.06547)
    - Last updated: March 2026\*

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|

5 mappings to 1 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=AST01) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM01:2025 · Prompt Injection](../../llm/2025/llm01.md){ .chip .chip--llm } [LLM03:2025 · Supply Chain](../../llm/2025/llm03.md){ .chip .chip--llm } [AST03 · Over-Privileged Skills](ast03.md){ .chip .chip--agentic }

<div class="page-nav" markdown>
[:material-view-grid-outline: All Agentic Skills Top 10](index.md){ .md-button } [AST02 Supply Chain Compromise :material-arrow-right:](ast02.md){ .md-button }
</div>

!!! quote "Source"
    Converted from **[OWASP Agentic Skills Top 10 (2026)](https://owasp.github.io/www-project-agentic-skills-top-10/)** ([Markdown source](https://github.com/OWASP/www-project-agentic-skills-top-10/blob/main/ast01.md), snapshot 2026-12-09) — OWASP Foundation, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The project is an incubator project (v1.0, 2026 edition) in public review; consult the original for the current text.
