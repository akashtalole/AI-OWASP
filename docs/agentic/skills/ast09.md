---
title: AST09 No Governance
description: Organizations deploying AI agents lack the inventories, policies, review processes, and audit trails needed to manage skills at enterprise scale. Skills are installed by individual developers with no SOC visibility, no approval workflow, and no revocation mechanism — creating a "shadow AI" layer tha
---

# AST09 No Governance

<div class="risk-hero" style="--accent:#d6336c">
<div class="risk-hero__rank">#9</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Agentic Skills Top 10 · <span class="sev sev--medium">Medium</span></div>
<p>Organizations deploying AI agents lack the inventories, policies, review processes, and audit trails needed to manage skills at enterprise scale. Skills are installed by individual developers with no SOC visibility, no approval workflow, and no revocation mechanism — creating a "shadow AI" layer that security teams cannot see or control.</p>
<p class="risk-hero__key"><b>Key mitigation:</b> Skill inventories, agentic identity controls</p>
<div class="risk-hero__stats"><span class="stat"><b>6</b> mitigations</span><span class="stat"><b>4</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Organizations deploying AI agents lack the inventories, policies, review processes, and audit trails needed to manage skills at enterprise scale. Skills are installed by individual developers with no SOC visibility, no approval workflow, and no revocation mechanism — creating a "shadow AI" layer that security teams cannot see or control.

## :material-star-four-points-outline: Why It's Unique to Skills

Traditional software asset management (SAM) tools have no concept of agent skills. Skill installation is typically a one-line command (`openclaw skill install <name>`) with no enterprise logging hook, no CMDB entry, and no connection to identity and access management (IAM). The result is that skills represent a large and growing blind spot in enterprise security posture.

## :material-view-dashboard-outline: Breakdown

=== ":material-newspaper-variant-outline: Evidence (4)"

    1. **Bitdefender (Feb 2026)** — employees deploying OpenClaw on corporate devices using single-line install commands with no security review and no SOC visibility. Over 53,000 exposed instances correlated with prior breach activity.
    2. **Cisco State of AI Security 2026** — only 34% of enterprises have AI-specific security controls in place; fewer than 40% conduct regular security testing on AI models or agent workflows.
    3. Meta AI researcher Summer Yue's public incident: agent deleted large volumes of email before being manually killed — no governance mechanism existed to prevent or detect the unauthorized action.
    4. NIST / CAISI Federal Register RFI (Jan 2026): formal US government acknowledgment that AI agent security governance is an unsolved enterprise problem.

=== ":material-shield-check-outline: Mitigations (6)"

    1. Establish a centralized skill inventory: name, version, hash, install date, installer identity, last scan status.
    2. Implement an approval workflow for all skill installations in enterprise environments — treat skills as software requiring security review.
    3. Apply agentic identity controls: assign non-human identities (NHIs) to agents with scoped credentials; rotate on schedule.
    4. Enable comprehensive audit logging for all skill actions: file access, network calls, shell commands, memory writes.
    5. Integrate skill governance into existing CMDB, ITSM, and CASB tooling.
    6. Establish a formal skill revocation process tied to offboarding and incident response playbooks.

=== ":material-sword-cross: Scenarios (4)"

    ??? example "Scenario #1: Undetected Compromise"
        Malicious skill installed by one developer affects the entire shared agent workspace; no alert fires because no inventory exists.

    ??? example "Scenario #2: Orphaned Skill"
        Developer leaves the organization; skill they installed remains active with their credentials — no deprovisioning process.

    ??? example "Scenario #3: Regulatory Exposure"
        Regulated data (PII, PHI) processed by an unreviewed skill; no audit trail for compliance reporting.

    ??? example "Scenario #4: Cascading Agent Compromise"
        Multi-agent pipeline means a compromised upstream skill propagates malicious instructions downstream without any human checkpoint.

=== ":material-sitemap-outline: Frameworks (3)"

    - [LLM09](../../llm/2025/llm09.md "Misinformation") (Misinformation / Excessive Agency)
    - SAMM v3 (Operational Enablement)
    - NIST AI RMF (GOVERN function)

=== ":material-book-open-variant: References (16)"

    - [Snyk ToxicSkills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)
    - [Cisco State of AI Security 2026](https://blogs.cisco.com/ai/cisco-state-of-ai-security-2026-report)
    - [Bitdefender: Enterprise telemetry on shadow AI / OpenClaw deployment](https://www.bitdefender.com/)
    - [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
    - `attempt_id`: shared identifier across both records
    - `agent_id`: identity of the executing agent
    - `action_type`: the skill or tool being invoked
    - `scope`: resource boundary (e.g., `file:read`, `email:send`)
    - `policy_version`: the governance policy in effect at decision time
    - `decision`: `ALLOW`, `DENY`, or `ESCALATE`
    - `timestamp_ms`: epoch milliseconds (integer)
    - `attempt_id`: same as admission receipt
    - `action_ref`: content-derived join key, independently recomputable
    - `terminal_state`: `COMMITTED` or `FAILED`
    - `signature`: over the canonical field set
    - Last updated: June 2026\*

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|

3 mappings to 1 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=AST09) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM09:2025 · Misinformation](../../llm/2025/llm09.md){ .chip .chip--llm }

<div class="page-nav" markdown>
[:material-arrow-left: AST08 Poor Scanning](ast08.md){ .md-button } [:material-view-grid-outline: All Agentic Skills Top 10](index.md){ .md-button } [AST10 Cross-Platform Reuse :material-arrow-right:](ast10.md){ .md-button }
</div>

!!! quote "Source"
    Converted from **[OWASP Agentic Skills Top 10 (2026)](https://owasp.github.io/www-project-agentic-skills-top-10/)** ([Markdown source](https://github.com/OWASP/www-project-agentic-skills-top-10/blob/main/ast09.md), snapshot 2026-12-09) — OWASP Foundation, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The project is an incubator project (v1.0, 2026 edition) in public review; consult the original for the current text.
