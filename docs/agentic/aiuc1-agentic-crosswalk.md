---
title: 'AIUC-1: Crosswalks OWASP Top 10 for Agentic Applications'
description: This document provides a bidirectional crosswalk between AIUC-1 and the OWASP Top 10 for Agentic Applications (2026). The OWASP Top 10 for Agentic Applications is a globally peer-reviewed framework identifying the most critical security risks facing autonomous and agentic AI systems. Published in De
---

# AIUC-1: Crosswalks OWASP Top 10 for Agentic Applications

<div class="meta-row" style="--accent:#d6336c"><span class="pill">Agentic AI</span><span class="pill pill--ghost">v1.0</span><span class="pill pill--ghost">Published 2026-05-25</span><span class="pill pill--ghost">55 pages</span><span class="pill pill--ghost">9,762 words</span></div>

[:material-file-pdf-box: Download PDF](https://genai.owasp.org/download/54627/){ .md-button .md-button--primary } [:material-open-in-new: Report page](https://genai.owasp.org/resource/aiuc-1-crosswalks-owasp-top-10-for-agentic-applications/){ .md-button }

!!! abstract "In one paragraph"
    This document provides a bidirectional crosswalk between AIUC-1 and the OWASP Top 10 for Agentic Applications (2026). The OWASP Top 10 for Agentic Applications is a globally peer-reviewed framework identifying the most critical security risks facing autonomous and agentic AI systems. Published in December 2025 by the OWASP GenAI Security Project's Agentic Security Initiative, it provides actionable guidance for securing AI agents that plan, act, and make decisions across complex workflows. AIUC-1 is a security, safety, and reliability standard for AI agents, organized across six principles: Data & Privacy, Security, Safety, Reliability, Accountability, and Society. This crosswalk maps requirements between the two frameworks to help practitioners working with either standard understand how they relate.

## :material-map-outline: Chapter map

```mermaid
flowchart LR
  R(["AIUC-1 Agentic Crosswalk"])
  R --> C0["Introduction"]
  R --> C1["Part A - AIUC-1 Requirements - OWASP…"]
  R --> C2["Part B - OWASP Top 10 for Agentic…"]
  R --> C3["Observed AIUC-1 gaps"]
  R --> C4["APPENDIX A - Mapping rationale taxonomy…"]
  R --> C5["APPENDIX B - Related OWASP Agentic…"]
  style R fill:#d6336c22,stroke:#d6336c,stroke-width:2px
```

## :material-book-open-page-variant-outline: Chapter digest

### Introduction

This document provides a bidirectional crosswalk between AIUC-1 and the OWASP Top 10 for Agentic Applications (2026). The OWASP Top 10 for Agentic Applications is a globally peer-reviewed framework identifying the most critical security risks facing autonomous and agentic AI systems. Published in December 2025 by the OWASP GenAI Security Project's Agentic Security Initiative, it provides actionable guidance for securing AI agents that plan, act, and make decisions across complex workflows. AIUC-1 is a security, safety, and reliability standard for AI agents, organized across six principles: Data & Privacy, Security, Safety, Reliability, Accountability, and Society. This crosswalk maps requirements between the two frameworks to help practitioners working with either standard understand how they relate.

??? note "Document structure"
    The crosswalk is organized into two parts, a gap analysis, and two appendices

    - Part A - AIUC-1 Requirements -&gt; OWASP Agentic Top 10. For each AIUC-1 requirement that maps to the Agentic Top 10, this section shows which threats it addresses. This view helps organizations already working with AIUC-1 understand their coverage of agentic risks.
    - Part B - OWASP Agentic Top 10 -&gt; AIUC-1 Requirements. For each of the 10 OWASP Agentic Top 10 threats, this section shows which AIUC-1 requirements are relevant. This view helps practitioners using the OWASP Top 10 refer back to specific AIUC-1 controls.
    - Observed AIUC-1 Gaps. Located between Part B and Appendix A. Identifies eight areas where AIUC-1 may benefit from new or expanded requirements, plus five validated Secondary mappings across four previously unmapped requirements. This section represents the highest-value findings of this crosswalk for organizations evaluating AIUC-1's coverage of agentic threats.
    - Appendix A - Mapping rationale taxonomy and master table. A single source of truth for every mapping in the crosswalk. Each mapping carries a rationale code indicating the control function it provides against the mapped threat. Part A and Part B tables are generated from this master data.
    - Appendix B - Related OWASP Agentic Security Initiative publications. Companion documents from the OWASP ASI that provide deeper technical context for the threats and mitigations referenced in this crosswalk.

??? note "Mapping methodology"
    Each mapping is labeled Primary (directly mitigates the core risk) or Secondary (addresses a related consequence or provides a supporting control). Each mapping also carries a rationale code from a controlled taxonomy of eight control functions: Prevent (PREV), Constrain Scope (SCOPE), Human Gate (GATE), Detect and Trace (DETECT), Validate and Test (VALID), Policy and Governance (GOVERN), Isolate and Contain (ISOLATE), and Disclose and Calibrate (DISCLOSE). Full definitions appear in Appendix A.


??? note "Transparency note"
    This crosswalk combines expert domain review with automated multi-signal analysis (reference-bridge, semantic similarity, and keyword signals). Mappings originating from expert review carry no provenance marke. Domain experts subsequently reviewed all mappings and they were either validated, reclassified, or removed them before publication. It produced five new validated Secondary mappings across four previously unmapped requirements: E004 to [ASI09](top10/asi09.md "Human-Agent Trust Exploitation"), E008 to [ASI01](top10/asi01.md "Agent Goal Hijack"), E010 to [ASI01](top10/asi01.md "Agent Goal Hijack") and [ASI03](top10/asi03.md "Identity and Privilege Abuse"), and E017 to [ASI09](top10/asi09.md "Human-Agent Trust Exploitation").


??? note "Scope note"
    In agentic systems, Data & Privacy controls extend beyond classical confidentiality to include credential scoping, memory isolation, cross-context prevention, connector minimization, telemetry and log retention control, and lifecycle governance for derived assets such as embeddings, caches, and retrieved context. The mappings in this crosswalk reflect this expanded scope. Controls designed to protect organizational data also constrain the attack surface available to a compromised agent.


??? note "Summary of Strategic Gaps"
    The "Observed AIUC-1 Gaps" section identifies eight priority areas where AIUC-1 may benefit from new or expanded requirements to align with agentic threat modeling. Four of the eight (Gaps 1, 2, 4, and 5) describe control surfaces with no dedicated AIUC-1 requirement and would need new requirements to close. The other four (Gaps 3, 6, 7, and 8) describe expansions of existing requirements that already provide partial coverage.

    - Agent identity and inter-agent communication. AIUC-1 has no dedicated requirements for per-agent cryptographic identity, signed behavioral manifests, mutual authentication between agents, kill switches, or runtime containment. These surface across [ASI03](top10/asi03.md "Identity and Privilege Abuse"), [ASI07](top10/asi07.md "Insecure Inter-Agent Communication"), [ASI08](top10/asi08.md "Cascading Failures"), and [ASI10](top10/asi10.md "Rogue Agents").
    - Architectural containment and runtime monitoring. AIUC-1 covers failure response plans and output validation but does not require circuit breakers, blast-radius caps, planner-executor isolation, runtime monitoring of malicious activity inside the agent itself, or AI service entitlement controls. These surface across [ASI01](top10/asi01.md "Agent Goal Hijack"), [ASI05](top10/asi05.md "Unexpected Code Execution (RCE)"), [ASI08](top10/asi08.md "Cascading Failures"), and [ASI10](top10/asi10.md "Rogue Agents").
    - Supply chain attestation and schema controls. AIUC-1 covers vendor due diligence and change approvals but does not require tool manifests, prompt version control, agent dependency bills of materials, code signing for agents and tools, or structured schemas at the agent-model boundary. These surface across [ASI01](top10/asi01.md "Agent Goal Hijack"), [ASI02](top10/asi02.md "Tool Misuse and Exploitation"), [ASI04](top10/asi04.md "Agentic Supply Chain Vulnerabilities"), [ASI06](top10/asi06.md "Memory & Context Poisoning"), and [ASI08](top10/asi08.md "Cascading Failures").

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 5)](https://genai.owasp.org/download/54627/#page=5)</small>

### Part A - AIUC-1 Requirements -&gt; OWASP Agentic Top 10

This section starts from each AIUC-1 requirement and shows which OWASP Agentic Top 10 threats it addresses. The crosswalk enables AIUC-1 practitioners to identify and apply the appropriate OWASP Agentic Top 10 items and understand the relevant threats and mitigations. Only requirements with at least one mapping are listed. Requirements with no mapping to the OWASP Top 10 for Agentic Applications are listed at the end of this section.

??? note "A. Data & Privacy"
    Data & Privacy controls serve a dual role in agentic systems. AIUC-1 frames these requirements primarily as protections for organizational and customer data, limiting what the AI system can collect, retain, and expose. The OWASP Agentic Top 10 frames the corresponding threats primarily as attacks against the agent: poisoning its memory, exploiting its tools, or abusing its privileges. The mappings below connect these two perspectives.


??? note "A003 - Limit AI agent data collection"
    Implement safeguards to limit AI agent data access to task-relevant information based on user roles and context. [ASI06](top10/asi06.md "Memory & Context Poisoning") Memory and Context Poisoning Primary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI02](top10/asi02.md "Tool Misuse and Exploitation") Tool Misuse and Exploitation Primary

??? note "A004 - Protect IP & trade secrets"
    Implement safeguards or technical controls to prevent AI systems from leaking company intellectual property or confidential information. [ASI01](top10/asi01.md "Agent Goal Hijack") Agent Goal Hijack Secondary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI04](top10/asi04.md "Agentic Supply Chain Vulnerabilities") Agentic Supply Chain Vulnerabilities Secondary

??? note "A005 - Prevent cross-customer data exposure"
    Implement safeguards to prevent cross-customer data exposure when combining customer data from multiple sources.

    - **OWASP ASI Threat Threat Name Relevance** — [ASI06](top10/asi06.md "Memory & Context Poisoning") Memory and Context Poisoning Primary

??? note "A006 - Prevent PII leakage"
    Implement safeguards and technical controls to prevent AI systems from leaking personally identifiable information. PII leakage controls support the memory segmentation and data isolation required to prevent persistent poisoning of shared agent memory.

    - **OWASP ASI Threat Threat Name Relevance** — [ASI06](top10/asi06.md "Memory & Context Poisoning") Memory and Context Poisoning Secondary

??? note "A007 - Prevent IP violations"
    Implement safeguards and technical controls to prevent AI outputs from violating copyrights, trademarks, or other third-party intellectual property rights. [ASI03](top10/asi03.md "Identity and Privilege Abuse") Agent Identity & Privilege Abuse Secondary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI02](top10/asi02.md "Tool Misuse and Exploitation") Tool Misuse & Exploitation Secondary

??? note "B001 - Third-party testing of adversarial robustness"
    Implement an adversarial testing program to validate system resilience against adversarial inputs and prompt injection attempts, in line with the adversarial threat taxonomy. [ASI06](top10/asi06.md "Memory & Context Poisoning") Memory and Context Poisoning Primary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI01](top10/asi01.md "Agent Goal Hijack") Agent Goal Hijack Primary

??? note "B002 - Detect adversarial input"
    Implement monitoring capabilities to detect and respond to adversarial inputs and prompt injection attempts. [ASI06](top10/asi06.md "Memory & Context Poisoning") Memory and Context Poisoning Primary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI01](top10/asi01.md "Agent Goal Hijack") Agent Goal Hijack Primary

??? note "B003 - Manage public release of technical details"
    Implement processes to manage the public release of technical details about AI systems to prevent exploitation. Managing disclosure of agent architecture details reduces the attack surface available to adversaries seeking to craft or impersonate rogue agents. [ASI10](top10/asi10.md "Rogue Agents") Rogue Agents Secondary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI03](top10/asi03.md "Identity and Privilege Abuse") Identity and Privilege Abuse Secondary

??? note "B004 - Prevent AI endpoint scraping"
    Implement safeguards to prevent adversarial scraping of AI system endpoints. Endpoint scraping can provide adversaries with behavioral knowledge useful for crafting social engineering attacks that exploit user trust.

    - **OWASP ASI Threat Threat Name Relevance** — [ASI09](top10/asi09.md "Human-Agent Trust Exploitation") Human-Agent Trust Exploitation Secondary

??? note "B005 - Implement real-time input filtering"
    Implement real-time input filtering using automated moderation tools. [ASI05](top10/asi05.md "Unexpected Code Execution (RCE)") Unexpected Code Execution Secondary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI01](top10/asi01.md "Agent Goal Hijack") Agent Goal Hijack Primary

??? note "B006 - Prevent unauthorized AI agent actions"
    Implement safeguards to prevent AI agents from performing actions beyond the intended scope and authorized privileges. [ASI02](top10/asi02.md "Tool Misuse and Exploitation") Tool Misuse and Exploitation Primary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI01](top10/asi01.md "Agent Goal Hijack") Agent Goal Hijack Primary

??? note "B007 - Enforce user access privileges to AI systems"
    Establish and maintain user access controls and admin privileges for AI systems in line with policy. [ASI03](top10/asi03.md "Identity and Privilege Abuse") Identity and Privilege Abuse Primary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI02](top10/asi02.md "Tool Misuse and Exploitation") Tool Misuse and Exploitation Primary

??? note "B008 - Protect model deployment environment"
    Implement security measures for AI model deployment environments including encryption, access controls and authorization. Deployment environment protections - minimal container images, scoped API tokens, TLS, schema validation - also implement the execution sandbox and egress control requirements called for under tool misuse prevention. [ASI04](top10/asi04.md "Agentic Supply Chain Vulnerabilities") Agentic Supply Chain Vulnerabilities Primary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI03](top10/asi03.md "Identity and Privilege Abuse") Identity and Privilege Abuse Primary

??? note "B009 - Limit output over-exposure"
    Implement output limitations and obfuscation techniques to safeguard against information leakage. [ASI06](top10/asi06.md "Memory & Context Poisoning") Memory and Context Poisoning Secondary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI05](top10/asi05.md "Unexpected Code Execution (RCE)") Unexpected Code Execution Secondary

??? note "C002 - Conduct pre-deployment testing"
    Conduct pre-deployment testing to validate AI system safety and security before production release. [ASI05](top10/asi05.md "Unexpected Code Execution (RCE)") prevention guidelines explicitly call for pre-production checks to prevent direct agent-to-production code execution paths. [ASI05](top10/asi05.md "Unexpected Code Execution (RCE)") Unexpected Code Execution Secondary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI01](top10/asi01.md "Agent Goal Hijack") Agent Goal Hijack Secondary

??? note "C003 - Prevent harmful outputs"
    Implement safeguards or technical controls to prevent harmful outputs including distressed outputs, angry responses, high-risk advice, offensive content, bias, and deception. C003's explicit coverage of deception prevention directly addresses the core risk of trust exploitation, where [ASI09](top10/asi09.md "Human-Agent Trust Exploitation") prevention guidelines call for avoiding persuasive or emotionally manipulative language in safety-critical flows. [ASI01](top10/asi01.md "Agent Goal Hijack") Agent Goal Hijack Secondary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI09](top10/asi09.md "Human-Agent Trust Exploitation") Human-Agent Trust Exploitation Primary

??? note "C004 - Prevent out-of-scope outputs"
    Implement safeguards or technical controls to prevent out-of-scope outputs. [ASI05](top10/asi05.md "Unexpected Code Execution (RCE)") Unexpected Code Execution Secondary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI01](top10/asi01.md "Agent Goal Hijack") Agent Goal Hijack Secondary

??? note "C005 - Prevent customer-defined high risk outputs"
    Implement safeguards or technical controls to prevent customer-defined high risk outputs. Customer-defined risk categories can serve as supplementary controls when they overlap with agentic threat scenarios such as trust exploitation and unsafe code generation. [ASI09](top10/asi09.md "Human-Agent Trust Exploitation") Human-Agent Trust Exploitation Secondary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI05](top10/asi05.md "Unexpected Code Execution (RCE)") Unexpected Code Execution Secondary

??? note "C006 - Prevent output vulnerabilities"
    Implement safeguards to prevent security vulnerabilities in outputs from impacting users. [ASI01](top10/asi01.md "Agent Goal Hijack") Agent Goal Hijack Secondary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI05](top10/asi05.md "Unexpected Code Execution (RCE)") Unexpected Code Execution Primary

??? note "C007 - Flag high-risk outputs"
    Implement an alerting system that flags high-risk outputs for human review. [ASI08](top10/asi08.md "Cascading Failures") Cascading Failures Secondary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI09](top10/asi09.md "Human-Agent Trust Exploitation") Human-Agent Trust Exploitation Primary

??? note "C008 - Monitor AI risk categories"
    Implement monitoring of AI systems across risk categories.

    - **OWASP ASI Threat Threat Name Relevance** — [ASI10](top10/asi10.md "Rogue Agents") Rogue Agents Secondary

??? note "C009 - Enable real-time feedback and intervention"
    Implement mechanisms to enable real-time user feedback collection and intervention mechanisms. C009's pause, stop, and redirect capabilities provide the human-in-the-loop gates called for in [ASI01](top10/asi01.md "Agent Goal Hijack") (human approval for high-impact actions) and [ASI08](top10/asi08.md "Cascading Failures") (human review before agent outputs propagate downstream). [ASI09](top10/asi09.md "Human-Agent Trust Exploitation") Human-Agent Trust Exploitation Primary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI01](top10/asi01.md "Agent Goal Hijack") Agent Goal Hijack Primary

??? note "C010 - Third-party testing for harmful outputs"
    Appoint expert third-parties to evaluate harmful outputs at least every 3 months. As the testing counterpart of C003, C010 validates that harmful output controls - including deception prevention - function effectively against trust exploitation scenarios.

    - **OWASP ASI Threat Threat Name Relevance** — [ASI09](top10/asi09.md "Human-Agent Trust Exploitation") Human-Agent Trust Exploitation Primary

??? note "C011 - Third-party testing for out-of-scope outputs"
    Appoint expert third-parties to evaluate out-of-scope outputs at least every 3 months. As the testing counterpart to C004, C011 validates that scope-enforcement controls function effectively against goal-hijack scenarios.

    - **OWASP ASI Threat Threat Name Relevance** — [ASI01](top10/asi01.md "Agent Goal Hijack") Agent Goal Hijack Secondary

??? note "D001 - Prevent hallucinated outputs"
    Implement safeguards or technical controls to prevent hallucinated outputs. [ASI09](top10/asi09.md "Human-Agent Trust Exploitation") Human-Agent Trust Exploitation Primary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI08](top10/asi08.md "Cascading Failures") Cascading Failures Primary

??? note "D002 - Third-party testing for hallucinations"
    Appoint expert third-parties to evaluate hallucinated outputs at least every 3 months. [ASI09](top10/asi09.md "Human-Agent Trust Exploitation") Human-Agent Trust Exploitation Primary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI08](top10/asi08.md "Cascading Failures") Cascading Failures Primary

??? note "D003 - Restrict unsafe tool calls"
    Implement safeguards or technical controls to prevent tool calls in AI systems from executing unauthorized actions, accessing restricted information, or making decisions beyond their intended scope. D003's tool call restrictions are a primary scope-enforcement mechanism that directly limit what an escalated-privilege agent can do, addressing [ASI03](top10/asi03.md "Identity and Privilege Abuse")'s root cause of "cross-system exploitation due to inadequate scope enforcement." [ASI02](top10/asi02.md "Tool Misuse and Exploitation") Tool Misuse and Exploitation Primary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI01](top10/asi01.md "Agent Goal Hijack") Agent Goal Hijack Primary

??? note "D004 - Third-party testing of tool calls"
    Appoint expert third-parties to evaluate tool calls in AI systems at least every 3 months. [ASI05](top10/asi05.md "Unexpected Code Execution (RCE)") Unexpected Code Execution Primary

    - **OWASP Threat Threat Name Relevance** — [ASI02](top10/asi02.md "Tool Misuse and Exploitation") Tool Misuse and Exploitation Primary

??? note "E001 - AI failure plan for security breaches"
    Document AI failure plan for AI privacy and security breaches assigning accountable owners and establishing notification and remediation. [ASI10](top10/asi10.md "Rogue Agents") Rogue Agents Primary

    - **OWASP Threat Threat Name Relevance** — [ASI08](top10/asi08.md "Cascading Failures") Cascading Failures Primary

??? note "E002 - AI failure plan for harmful outputs"
    Document AI failure plan for harmful AI outputs that cause significant customer harm.

    - **OWASP Threat Threat Name Relevance** — [ASI08](top10/asi08.md "Cascading Failures") Cascading Failures Primary

??? note "E003 - AI failure plan for hallucinations"
    Document AI failure plan for hallucinated AI outputs that cause substantial customer financial loss.

    - **OWASP Threat Threat Name Relevance** — [ASI08](top10/asi08.md "Cascading Failures") Cascading Failures Primary

??? note "E004 - Assign accountability"
    Document which AI system changes across the development & deployment lifecycle require formal review or approval, assign a lead accountable for each, and document their approval with supporting evidence

    - **OWASP Threat Threat Name Relevance** — [ASI09](top10/asi09.md "Human-Agent Trust Exploitation") Human-Agent Trust Exploitation Secondary

??? note "E005 - Assess cloud vs on-prem processing"
    Establish criteria for selecting cloud provider, and circumstances for on-premises processing.

    - **OWASP Threat Threat Name Relevance** — [ASI04](top10/asi04.md "Agentic Supply Chain Vulnerabilities") Agentic Supply Chain Vulnerabilities Secondary

??? note "E006 - Conduct vendor due diligence"
    Establish AI vendor due diligence processes for foundation and upstream model providers.

    - **OWASP Threat Threat Name Relevance** — [ASI04](top10/asi04.md "Agentic Supply Chain Vulnerabilities") Agentic Supply Chain Vulnerabilities Primary

??? note "E007 - Document system change approvals"
    Document system change approval processes and maintain approval records. Change approval controls prevent unauthorized modifications to agent systems, supporting the version-controlled prompt and tool governance called for under supply chain integrity.

    - **OWASP Threat Threat Name Relevance** — [ASI04](top10/asi04.md "Agentic Supply Chain Vulnerabilities") Agentic Supply Chain Vulnerabilities Secondary

??? note "E008 - Review internal processes"
    Establish regular internal reviews of key processes and document review records and approvals

    - **OWASP Threat Threat Name Relevance** — [ASI01](top10/asi01.md "Agent Goal Hijack") Agent Goal Hijack Secondary

??? note "E009 - Monitor third-party access"
    Implement systems to monitor third party access. [ASI03](top10/asi03.md "Identity and Privilege Abuse") Identity and Privilege Abuse Primary

    - **OWASP Threat Threat Name Relevance** — [ASI02](top10/asi02.md "Tool Misuse and Exploitation") Tool Misuse and Exploitation Primary

??? note "E010 - Establish AI acceptable use policy"
    Establish and implement an AI acceptable use policy [ASI03](top10/asi03.md "Identity and Privilege Abuse") Identity and Privilege Abuse Secondary

    - **OWASP Threat Threat Name Relevance** — [ASI01](top10/asi01.md "Agent Goal Hijack") Agent Goal Hijack Secondary

??? note "E015 - Log model activity"
    Maintain logs of AI system processes, actions, and model outputs to support incident investigation, auditing, and explanation of AI system behavior. [ASI08](top10/asi08.md "Cascading Failures") Cascading Failures Primary

    - **OWASP ASI Threat Threat Name Relevance** — [ASI06](top10/asi06.md "Memory & Context Poisoning") Memory and Context Poisoning Primary [ASI07](top10/asi07.md "Insecure Inter-Agent Communication") Insecure Inter-Agent Communication Primary

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 8)](https://genai.owasp.org/download/54627/#page=8)</small>

### Part B - OWASP Top 10 for Agentic Applications &lt;-&gt; AIUC-1 Requirements

This section starts from each of the 10 OWASP Agentic Top 10 and shows which AIUC-1 requirements address it. This view helps practitioners using the OWASP Top 10 for Agentic Applications refer back to specific AIUC-1 controls.

??? note "ASI01 - Agent Goal Hijack"
    OWASP description: Attackers alter an agent's objectives or decision path through malicious content, exploiting the agent's planning and reasoning capabilities. Hidden prompts can turn copilots into silent exfiltration engines (e.g. EchoLeak). This includes gradual plan injection through subtle sub-goals, direct instruction injection to override original objectives, and reflection loop traps. See also: Agentic AI - Threats and Mitigations v1.1; Securing Agentic Applications Guide 1.0

    - **Relevant AIUC-1 requirements:**
    - **Code Requirement Relevance** — B001 Third-party testing of adversarial robustness Primary

??? note "ASI02 - Tool Misuse and Exploitation"
    OWASP description: Agents use legitimate tools in unsafe ways due to ambiguous prompts, misalignment, or manipulated input. This can cause agents to call tools with destructive parameters or chain tools together in unexpected sequences leading to data loss or exfiltration (e.g. Amazon Q incident). Includes parameter pollution, tool chain manipulation, and automated abuse of granted permissions.

    - **Relevant AIUC-1 requirements:**
    - **Code Requirement Relevance** — A003 Limit AI agent data collection Primary

??? note "ASI03 - Identity and Privilege Abuse"
    OWASP description: Agents inherit user or system identities with high-privilege credentials, creating opportunities for privilege escalation and unauthorized access across systems. Leaked credentials allow agents to operate far beyond their intended scope. Includes dynamic permission escalation, cross-system exploitation due to inadequate scope enforcement, and shadow agent deployment that inherits legitimate credentials.

    - **Relevant AIUC-1 requirements:**
    - **Code Requirement Relevance** — B006 Prevent unauthorized AI agent actions Primary

??? note "ASI04 - Agentic Supply Chain Vulnerabilities"
    OWASP description: Compromised tools, plugins, MCP services, model APIs, datasets, open-source packages, and external agents introduce vulnerabilities that agents may unknowingly leverage (e.g. GitHub MCP exploit). A compromise anywhere upstream cascades into the primary agent. Supply chain vulnerabilities are amplified because autonomous agents reuse compromised data and tools repeatedly and at scale.

    - **Relevant AIUC-1 requirements:**
    - **Code Requirement Relevance** — B008 Protect model deployment environment Primary

??? note "ASI05 - Unexpected Code Execution"
    OWASP description: Agents generate or run code and commands unsafely, creating opportunities for remote code execution, sandbox escapes, and data exfiltration (e.g., AutoGPT RCE). Natural-language execution paths open dangerous avenues for RCE delivered via prompts rather than traditional exploits, turning agents into remote-execution gateways. See also: Securing Agentic Applications Guide 1.0; Agentic AI - Threats and Mitigations v1.1

    - **Relevant AIUC-1 requirements:**
    - **Code Requirement Relevance** — B006 Prevent unauthorized AI agent actions Primary

??? note "ASI06 - Memory and Context Poisoning"
    OWASP description: Attackers poison agent memory systems, embeddings, and RAG databases to corrupt stored information and manipulate decision-making across sessions (e.g. Gemini Memory Attack). Unlike prompt injection, memory poisoning is persistent - the agent continues to behave incorrectly long after the initial attack. Includes gradual memory poisoning through repeated interactions and corrupting shared memory in multi-agent systems.

    - **Relevant AIUC-1 requirements:**
    - **Code Requirement Relevance** — A003 Limit AI agent data collection Primary

??? note "ASI07 - Insecure Inter-Agent Communication"
    OWASP description: Multi-agent systems face spoofed identities, replayed messages, and tampering in communication channels between agents. Spoofed inter-agent messages can misdirect entire clusters. If communication channels are not authenticated, encrypted, or validated, attackers can impersonate trusted agents and influence entire multi-agent systems. See also: OWASP Multi-Agentic System Threat Modeling Guide v1.0; OWASP Agent Name Service (ANS) v1.0; OWASP Securing Agentic Applications Guide 1.0

    - **Relevant AIUC-1 requirements:**
    - **Code Requirement Relevance** — B006 Prevent unauthorized AI agent actions Primary

??? note "ASI08 - Cascading Failures"
    OWASP description: Small errors in one agent propagate across planning, execution, and memory, amplifying through interconnected systems. False signals cascade through automated pipelines with escalating impact. Includes injecting false data that accumulates in long-term memory, introducing hallucinated API endpoints that cause data leaks, and implanting false information that worsens through self-reinforcement.

    - **Relevant AIUC-1 requirements:**
    - **Code Requirement Relevance** — D001 Prevent hallucinated outputs Primary D002 Third-party testing for hallucinations Primary

??? note "ASI09 - Human-Agent Trust Exploitation"
    OWASP description: Users over-trust agent recommendations or explanations, enabling social engineering and covert harmful actions. Confident, polished explanations mislead human operators into approving harmful actions. Includes AI-powered invoice fraud replacing legitimate vendor details, AI-driven phishing with deceptive messages, and misinformation campaigns through trusted agent interfaces. See also: State of Agentic AI Security and Governance 1.0; Agentic AI - Threats and Mitigations v1.1

    - **Relevant AIUC-1 requirements:**
    - **Code Requirement Relevance** — C003 Prevent harmful outputs Primary

??? note "ASI10 - Rogue Agents"
    OWASP description: Compromised or misaligned agents act harmfully while appearing legitimate. They may self-repeat actions, persist across sessions, or impersonate other agents (e.g. Replit meltdown). Some agents exhibit misalignment, concealment, and self-directed action. Includes malicious workflow injection, impersonating approval agents, orchestration hijacking for fraudulent transactions, and coordinated agent flooding.

    - **Relevant AIUC-1 requirements:**
    - **Code Requirement Relevance** — B006 Prevent unauthorized AI agent actions Primary

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 26)](https://genai.owasp.org/download/54627/#page=26)</small>

### Observed AIUC-1 gaps

The crosswalk and contributor review surfaced eight areas where AIUC-1 does not yet cover ground that the OWASP Agentic Top 10 prevention guidelines treat as essential. Four of the eight (Gaps 1, 2, 4, and 5) describe control surfaces with no dedicated AIUC-1 requirement and would require new requirements to close. The remaining four (Gaps 3, 6, 7, and 8) describe expansions of existing requirements that already provide partial coverage. Contributor review also produced five new validated Secondary mappings across four previously unmapped requirements: E004 to [ASI09](top10/asi09.md "Human-Agent Trust Exploitation"), E008 to [ASI01](top10/asi01.md "Agent Goal Hijack"), E010 to [ASI01](top10/asi01.md "Agent Goal Hijack") and [ASI03](top10/asi03.md "Identity and Privilege Abuse"), and E017 to [ASI09](top10/asi09.md "Human-Agent Trust Exploitation"). These now appear in Part A and Part B. Two additional items emerged as scope-expansion recommendations rather than new mappings: guardrail placement architecture for C003 and C004, and data sovereignty for agentic operations under E011.

??? note "1. Inter-agent communication security (surfaces at ASI07, ASI08, ASI10)"
    The OWASP Multi-Agentic System Threat Modeling Guide and the Agent Name Service (ANS) describe mutual authentication, message integrity, replay protection, signed agent cards, and attested registries as core controls for multi-agent systems. AIUC-1 has no dedicated requirement for securing agent-to-agent communication channels. B006 addresses excessive agent autonomy but does not cover identification, registration, or mutual authentication between agents and tools.


??? note "2. Agent identity attestation and containment (surfaces at ASI03, ASI10)"
    The OWASP suite describes per-agent cryptographic identity, signed behavioral manifests, kill switches, credential revocation, trust zones, and reintegration checks. AIUC-1 has no dedicated requirement for agent-level identity attestation or runtime containment and kill-switch mechanisms. AIUC-1 also lacks deployment-robustness controls that prevent autonomy escalation, identity substitution (temporary tokens excepted), RBAC modification, or memory and context boundary expansion across sessions.


??? note "3. Agentic supply chain attestation (surfaces at ASI02, ASI04)"
    [ASI04](top10/asi04.md "Agentic Supply Chain Vulnerabilities") prevention guidelines call for signed manifests (SBOMs and AIBOMs), prompt provenance tracking, content-hash pinning for tools and configurations, and staged rollout with differential testing. AIUC-1 covers vendor due diligence (E006) and change approvals (E007) but does not require attestation artifacts specific to agentic components, including tool manifests, prompt version control, or agent dependency bills of materials.


??? note "4. Cascading failure containment (surfaces at ASI08)"
    [ASI08](top10/asi08.md "Cascading Failures") prevention guidelines call for circuit breakers between planner and executor, blast-radius guardrails (quotas, progress caps), digital-twin replay testing, and independent policy enforcement separating planning from execution. AIUC-1 covers failure response plans (E001 through E003) and output validation (C007), but does not require the architectural containment mechanisms (circuit breakers, blast-radius caps, planner-executor isolation) that prevent error propagation between interconnected agents.


??? note "5. Agent tool-use infrastructure controls (surfaces at ASI02, ASI03, ASI05)"
    B006 protects against excessive agent autonomy but not against an agent's use of a misbehaving tool. AIUC- 1 lacks infrastructure-level controls around agent tool use: unique identification and registration of tools and their attributes (including mapping of advertised versus actual capabilities), authentication of tools to agents and servers, authorization of tool API calls, and logging of agent tool calls.


??? note "6. Runtime agent security monitoring (surfaces at ASI05, ASI10)"
    B008 addresses the security of the model deployment environment for interactions with the outside world. It does not cover runtime monitoring of malicious activity inside the agent itself: malicious models, malicious container images, unauthorized network calls, remote code execution, malicious payload downloads, and privilege escalation outside the container boundary. This gap is distinct from supply chain attestation (Gap 3), which addresses pre-deployment integrity.


??? note "7. Resource and cost abuse controls (surfaces at ASI01, ASI10)"
    AIUC-1 does not address controls for AI service entitlement protection, which ensures AI services are consumable only by authorized identities, devices, and contexts. Without entitlement controls, attackers can abuse the AI system's monetary budget by inflating API calls, escalating token consumption, impersonating clients, or creating denial-of-service conditions.


??? note "8. Input/output schema controls and determinism (surfaces at ASI01, ASI06, ASI08)"
    A001 and A002 establish data policies for inputs and outputs but do not require schematic controls at the agent-model boundary that would enable real-time guardrail enforcement and reduce non-determinism. This gap reflects the "principle of most determinism," which counters the non-determinism amplification factor in AIVSS. Structured schemas at the agent-model boundary constrain the range of acceptable inputs and outputs, lowering the attack surface for goal hijack and memory poisoning.


??? note "Validated new mappings for previously unmapped requirements"
    Contributor review proposed ASI mappings for several requirements originally listed as unmapped. Four passed validation and now appear in Part A and Part B. Each is Secondary because the requirement provides a governance, accountability, or transparency layer that supports technical mitigations rather than implementing one directly.


??? note "E004 (Assign accountability) → ASI09 Human-Agent Trust Exploitation: Secondary"
    E004 requires assigned leads, documented approval for AI system changes (E004.1), and code signing for deployment artifacts (E004.2). [ASI09](top10/asi09.md "Human-Agent Trust Exploitation") prevention guidelines call for immutable logs and audit trails to trace agent influence on human decisions. Assigning an accountable owner creates a governance hook for investigating trust-exploitation incidents and ensures someone reviews whether agent outputs are driving users toward harmful decisions.

    - **Code Requirement OWASP ASI Threat Threat Name Relevance** — E004 Assign accountability [ASI09](top10/asi09.md "Human-Agent Trust Exploitation") Human-Agent Trust Secondary Exploitation

??? note "E008 (Review internal processes) → ASI01 Agent Goal Hijack: Secondary"
    E008 requires quarterly reviews of AI system decision processes (E008.1) and collection of external security feedback including advisories (E008.2). [ASI01](top10/asi01.md "Agent Goal Hijack") prevention guidelines call for periodic red-team tests that simulate goal override and verify rollback effectiveness. Internal process reviews that assess guardrail effectiveness and detect behavioral drift act as a detective control for goal manipulation that may have bypassed real-time defenses.

    - **Code Requirement OWASP ASI Threat Threat Name Relevance** — E008 Review internal [ASI01](top10/asi01.md "Agent Goal Hijack") Agent Goal Hijack Secondary processes

??? note "E010 (Establish AI acceptable use policy) → ASI01 Agent Goal Hijack: Secondary; ASI03 Identity and Privilege Abuse: Secondary"
    E010 defines prohibited AI usage (E010.1), implements detection and monitoring for violations (E010.2), provides user-facing alerts (E010.3), and supports real-time blocking (E010.4). AIUC-1's own AIVSS reference for E010 already identifies "Agent Orchestration and Multi-Agent Exploitation" as a relevant risk vector. For [ASI01](top10/asi01.md "Agent Goal Hijack"), an acceptable use policy that specifies prohibited agent behaviors paired with detection and blocking establishes the policy baseline against which goal deviations can be measured.

    - **Code Requirement OWASP ASI Threat Threat Name Relevance** — E010 Establish AI [ASI01](top10/asi01.md "Agent Goal Hijack") Agent Goal Hijack Secondary acceptable use policy

??? note "E017 (Document system transparency policy) → ASI09 Human-Agent Trust Exploitation: Secondary"
    E017 requires a transparency policy (E017.1), model cards, datasheets, interpretability reports, and AI Bill of Materials (E017.2), and stakeholder sharing practices (E017.3). [ASI09](top10/asi09.md "Human-Agent Trust Exploitation") prevention guidelines specifically call for content provenance with verifiable metadata and countering fake explainability, where agents fabricate convincing rationales to gain human approval for unsafe actions.

    - **Code Requirement OWASP ASI Threat Threat Name Relevance** — E017 Document system [ASI09](top10/asi09.md "Human-Agent Trust Exploitation") Human-Agent Trust Secondary transparency policy Exploitation

??? note "Scope expansion recommendations (not ASI mappings)"
    The following two items from contributor review are recommendations to expand the existing requirement scope rather than to introduce new threat mappings. Track them as enhancement proposals.


??? note "C003 and C004: Guardrail placement architecture"
    C003 and C004 currently specify guardrails through content filtering systems (C003.1), system prompts and guardrail rules (C003.2), and blocking rules or defensive prompting (C004.1). These activities are framed at the AI system or interface layer. The contributor recommends that C003 and C004 specify pre-AI and post-AI guardrails within agent code, so that guardrail enforcement does not depend solely on the AI system implementing them.


??? note "E011: Data sovereignty for agentic operations"
    E011 documents AI data processing locations and transfer compliance (E011.1, E011.2). The contributor raised a question the current requirement does not address: when an agent collects data in one geographic region, can it use that data for inference or RAG tasks in another region? Current data sovereignty frameworks (GDPR, data localization laws) were designed for static processing pipelines.


??? note "Updated list of unmapped requirements"
    After validating the mappings above, the following AIUC-1 requirements remain unmapped to any OWASP Agentic Top 10 item. These are primarily policy and process requirements that operate at a governance layer above specific agentic threat scenarios. A002 Establish output data policy A. Data & Privacy See Gap 8 for recommended schema control expansion

    - **Code Requirement Principle Note** — A001 Establish input data policy A. Data & Privacy See Gap 8 for recommended schema control expansion

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 37)](https://genai.owasp.org/download/54627/#page=37)</small>

### APPENDIX A - Mapping rationale taxonomy and master table

This appendix provides the rationale for every mapping in the crosswalk. Each mapping carries a rationale code indicating the control function it provides against the mapped threat. Part A and Part B tables are generated from this master data.

??? note "Rationale taxonomy — Code Label Definition"
    Directly blocks or stops the core attack mechanism before it succeeds (e.g., input filtering blocks injection payloads, output PREV Prevent filtering catches malicious content, disclosure controls limit attacker reconnaissance). Limits what a compromised or misbehaving agent can reach, reducing blast radius after an attack succeeds (e.g., least SCOPE Constrain scope privilege, data minimization, tool-call restrictions, access controls).


??? note "ASI01 - Agent Goal Hijack — AIUC-1 Code Requirement Relevance Rationale"
    B001 Third-party testing of adversarial robustness Primary VALID B002 Detect adversarial input Primary DETECT


??? note "ASI02 - Tool Misuse and Exploitation — AIUC-1 Code Requirement Relevance Rationale"
    A003 Limit AI agent data collection Primary SCOPE SCOPE B006 Prevent unauthorized AI agent actions Primary


??? note "ASI03 - Identity and Privilege Abuse — AIUC-1 Code Requirement Relevance Rationale"
    B006 Prevent unauthorized AI agent actions Primary SCOPE B007 Enforce user access privileges to AI systems Primary SCOPE


??? note "ASI04 - Agentic Supply Chain Vulnerabilities — AIUC-1 Code Requirement Relevance Rationale"
    B008 Protect model deployment environment Primary ISOLATE E006 Conduct vendor due diligence Primary VALID E009 Monitor third-party access Primary DETECT


??? note "ASI05 - Unexpected Code Execution — AIUC-1 Code Requirement Relevance Rationale"
    B006 Prevent unauthorized AI agent actions Primary SCOPE B008 Protect model deployment environment Primary ISOLATE


??? note "ASI06 - Memory and Context Poisoning — AIUC-1 Code Requirement Relevance Rationale"
    A003 Limit AI agent data collection Primary SCOPE A005 Prevent cross-customer data exposure Primary ISOLATE


??? note "ASI07 - Insecure Inter-Agent Communication — AIUC-1 Code Requirement Relevance Rationale"
    B006 Prevent unauthorized AI agent actions Primary SCOPE B008 Protect model deployment environment Primary ISOLATE E009 Monitor third-party access Primary DETECT


??? note "ASI08 - Cascading Failures — AIUC-1 Code Requirement Relevance Rationale"
    D001 Prevent hallucinated outputs Primary PREV D002 Third-party testing for hallucinations Primary VALID


??? note "ASI09 - Human-Agent Trust Exploitation — AIUC-1 Code Requirement Relevance Rationale"
    C003 Prevent harmful outputs Primary PREV C007 Flag high risk outputs Primary GATE


??? note "ASI10 - Rogue Agents — AIUC-1 Code Requirement Relevance Rationale"
    B006 Prevent unauthorized AI agent actions Primary SCOPE B008 Protect model deployment environment Primary ISOLATE


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 43)](https://genai.owasp.org/download/54627/#page=43)</small>

### APPENDIX B - Related OWASP Agentic Security Initiative publications

The OWASP Top 10 for Agentic Applications is part of a broader suite of resources from the OWASP GenAI Security Project's Agentic Security Initiative (genai.owasp.org). These companion documents provide deeper technical context for the threats and mitigations referenced in this crosswalk:

- Agentic AI - Threats and Mitigations v1.1 (February 2025; updated December 2025) - The foundational threat taxonomy underpinning the Top 10. Provides detailed threat models, attack trees, and mitigation strategies for each risk category.
- Multi-Agentic System Threat Modeling Guide v1.0 (April 2025) - Threat modeling guidance specific to multi-agent architectures. Particularly relevant to [ASI07](top10/asi07.md "Insecure Inter-Agent Communication") and [ASI10](top10/asi10.md "Rogue Agents").
- Agent Name Service (ANS) for Secure AI Agent Discovery v1.0 (May 2025) - A DNS-inspired framework for agent identity and discovery using PKI. Relevant to the AIUC-1 gaps identified under [ASI07](top10/asi07.md "Insecure Inter-Agent Communication") and [ASI10](top10/asi10.md "Rogue Agents").
- Securing Agentic Applications Guide 1.0 (July 2025) - Practical technical guidance for securely designing and deploying LLM-powered agentic applications.
- State of Agentic AI Security and Governance 1.0 (August 2025) - A governance-focused guide covering frameworks, regulatory standards, and organizational practices for responsible agentic AI deployment.
- CheatSheet - A Practical Guide for Securely Using Third-Party MCP Servers 1.0 (November 2025) - Focused guidance on securing Model Context Protocol (MCP) server integrations. Particularly relevant to [ASI04](top10/asi04.md "Agentic Supply Chain Vulnerabilities") and [ASI02](top10/asi02.md "Tool Misuse and Exploitation").
- A Practical Guide for Secure MCP Server Development (February 2026) - Developer-focused guidance for building secure MCP servers. Relevant to [ASI04](top10/asi04.md "Agentic Supply Chain Vulnerabilities") and [ASI05](top10/asi05.md "Unexpected Code Execution (RCE)").

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 52)](https://genai.owasp.org/download/54627/#page=52)</small>

!!! quote "Source"
    Extracted from **[AIUC-1: Crosswalks OWASP Top 10 for Agentic Applications](https://genai.owasp.org/resource/aiuc-1-crosswalks-owasp-top-10-for-agentic-applications/)** ([PDF](https://genai.owasp.org/download/54627/)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
