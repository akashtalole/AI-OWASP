---
title: Crosswalk between the OWASP AI lists
description: How the LLM, Agentic, MCP and Data Security risk lists reference each other.
---

# :material-vector-intersection: Crosswalk between the lists

The OWASP GenAI lists are designed to be used together. The matrices below show where one list points at another — either through an explicit mapping table in a report, or because an entry's text cites the other risk by ID.

<span class="dot dot--strong"></span> explicit mapping table &nbsp; <span class="dot"></span> cited in the entry text

## Agentic Top 10 ↔ LLM Top 10 (2025)

| | [LLM01](llm/2025/llm01.md "Prompt Injection") | [LLM02](llm/2025/llm02.md "Sensitive Information Disclosure") | [LLM03](llm/2025/llm03.md "Supply Chain") | [LLM04](llm/2025/llm04.md "Data and Model Poisoning") | [LLM05](llm/2025/llm05.md "Improper Output Handling") | [LLM06](llm/2025/llm06.md "Excessive Agency") | [LLM07](llm/2025/llm07.md "System Prompt Leakage") | [LLM08](llm/2025/llm08.md "Vector and Embedding Weaknesses") | [LLM09](llm/2025/llm09.md "Misinformation") | [LLM10](llm/2025/llm10.md "Unbounded Consumption") |
|---|---|---|---|---|---|---|---|---|---|---|
| [ASI01](agentic/top10/asi01.md "Agent Goal Hijack") | <span class="dot dot--strong"></span> |  |  |  |  | <span class="dot dot--strong"></span> |  |  |  |  |
| [ASI02](agentic/top10/asi02.md "Tool Misuse and Exploitation") |  |  |  |  |  | <span class="dot dot--strong"></span> |  |  |  |  |
| [ASI03](agentic/top10/asi03.md "Identity and Privilege Abuse") | <span class="dot dot--strong"></span> | <span class="dot dot--strong"></span> |  |  |  | <span class="dot dot--strong"></span> |  |  |  |  |
| [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") |  |  | <span class="dot dot--strong"></span> |  |  |  |  |  |  |  |
| [ASI05](agentic/top10/asi05.md "Unexpected Code Execution (RCE)") | <span class="dot dot--strong"></span> |  |  |  | <span class="dot dot--strong"></span> |  |  |  |  |  |
| [ASI06](agentic/top10/asi06.md "Memory & Context Poisoning") | <span class="dot dot--strong"></span> |  |  | <span class="dot dot--strong"></span> |  |  |  | <span class="dot dot--strong"></span> |  |  |
| [ASI07](agentic/top10/asi07.md "Insecure Inter-Agent Communication") |  | <span class="dot dot--strong"></span> |  |  |  | <span class="dot dot--strong"></span> |  |  |  |  |
| [ASI08](agentic/top10/asi08.md "Cascading Failures") | <span class="dot dot--strong"></span> |  | <span class="dot"></span> | <span class="dot dot--strong"></span> |  | <span class="dot dot--strong"></span> |  | <span class="dot"></span> |  |  |
| [ASI09](agentic/top10/asi09.md "Human-Agent Trust Exploitation") | <span class="dot dot--strong"></span> |  |  |  | <span class="dot dot--strong"></span> | <span class="dot dot--strong"></span> |  |  | <span class="dot dot--strong"></span> |  |
| [ASI10](agentic/top10/asi10.md "Rogue Agents") | <span class="dot"></span> | <span class="dot dot--strong"></span> |  |  |  | <span class="dot"></span> |  |  | <span class="dot dot--strong"></span> |  |

## Agentic Top 10 ↔ Agentic threat taxonomy (T1–T17)

| | [T1](agentic/threat-taxonomy.md#t1 "Memory Poisoning") | [T2](agentic/threat-taxonomy.md#t2 "Tool Misuse") | [T3](agentic/threat-taxonomy.md#t3 "Privilege Compromise") | [T4](agentic/threat-taxonomy.md#t4 "Resource Overload") | [T5](agentic/threat-taxonomy.md#t5 "Cascading Hallucination Attacks") | [T6](agentic/threat-taxonomy.md#t6 "Intent Breaking & Goal Manipulation") | [T7](agentic/threat-taxonomy.md#t7 "Misaligned & Deceptive Behaviors") | [T8](agentic/threat-taxonomy.md#t8 "Repudiation & Untraceability") | [T9](agentic/threat-taxonomy.md#t9 "Identity Spoofing & Impersonation / Agent Identity Compromise") | [T10](agentic/threat-taxonomy.md#t10 "Overwhelming Human in the Loop") | [T11](agentic/threat-taxonomy.md#t11 "Unexpected RCE and Code Attacks") | [T12](agentic/threat-taxonomy.md#t12 "Agent Communication Poisoning") | [T13](agentic/threat-taxonomy.md#t13 "Rogue Agents in Multi-Agent Systems") | [T14](agentic/threat-taxonomy.md#t14 "Human Attacks on Multi-Agent Systems") | [T15](agentic/threat-taxonomy.md#t15 "Human Manipulation") | [T16](agentic/threat-taxonomy.md#t16 "Insecure Inter-Agent Protocol Abuse") | [T17](agentic/threat-taxonomy.md#t17 "Supply Chain Compromise") |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [ASI01](agentic/top10/asi01.md "Agent Goal Hijack") |  |  |  |  |  | <span class="dot dot--strong"></span> | <span class="dot dot--strong"></span> |  |  |  |  |  |  |  |  |  |  |
| [ASI02](agentic/top10/asi02.md "Tool Misuse and Exploitation") |  | <span class="dot dot--strong"></span> |  | <span class="dot dot--strong"></span> |  |  |  |  |  |  |  |  |  |  |  | <span class="dot dot--strong"></span> |  |
| [ASI03](agentic/top10/asi03.md "Identity and Privilege Abuse") |  |  | <span class="dot dot--strong"></span> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") |  | <span class="dot dot--strong"></span> |  |  |  |  |  |  |  |  | <span class="dot dot--strong"></span> | <span class="dot dot--strong"></span> | <span class="dot dot--strong"></span> |  |  | <span class="dot dot--strong"></span> | <span class="dot dot--strong"></span> |
| [ASI05](agentic/top10/asi05.md "Unexpected Code Execution (RCE)") |  |  |  |  |  |  |  |  |  |  | <span class="dot dot--strong"></span> |  |  |  |  |  |  |
| [ASI06](agentic/top10/asi06.md "Memory & Context Poisoning") | <span class="dot dot--strong"></span> |  |  | <span class="dot dot--strong"></span> |  | <span class="dot dot--strong"></span> |  |  |  |  |  | <span class="dot dot--strong"></span> |  |  |  |  |  |
| [ASI07](agentic/top10/asi07.md "Insecure Inter-Agent Communication") |  |  |  |  |  |  |  |  |  |  |  | <span class="dot dot--strong"></span> |  |  |  | <span class="dot dot--strong"></span> |  |
| [ASI08](agentic/top10/asi08.md "Cascading Failures") |  |  |  |  | <span class="dot dot--strong"></span> |  |  | <span class="dot dot--strong"></span> |  |  |  |  |  |  |  |  |  |
| [ASI09](agentic/top10/asi09.md "Human-Agent Trust Exploitation") |  |  |  |  |  |  | <span class="dot dot--strong"></span> | <span class="dot dot--strong"></span> |  | <span class="dot dot--strong"></span> |  |  |  |  |  |  |  |
| [ASI10](agentic/top10/asi10.md "Rogue Agents") |  |  |  |  |  |  |  |  |  |  |  |  | <span class="dot dot--strong"></span> | <span class="dot dot--strong"></span> | <span class="dot dot--strong"></span> |  |  |

## Data Security risks (DSGAI) → LLM & Agentic Top 10

Citations of LLM (2025) and ASI identifiers inside each DSGAI entry.

| | [LLM01](llm/2025/llm01.md "Prompt Injection") | [LLM02](llm/2025/llm02.md "Sensitive Information Disclosure") | [LLM03](llm/2025/llm03.md "Supply Chain") | [LLM04](llm/2025/llm04.md "Data and Model Poisoning") | [LLM05](llm/2025/llm05.md "Improper Output Handling") | [LLM06](llm/2025/llm06.md "Excessive Agency") | [LLM07](llm/2025/llm07.md "System Prompt Leakage") | [LLM08](llm/2025/llm08.md "Vector and Embedding Weaknesses") | [LLM09](llm/2025/llm09.md "Misinformation") | [LLM10](llm/2025/llm10.md "Unbounded Consumption") | [ASI01](agentic/top10/asi01.md "Agent Goal Hijack") | [ASI02](agentic/top10/asi02.md "Tool Misuse and Exploitation") | [ASI03](agentic/top10/asi03.md "Identity and Privilege Abuse") | [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") | [ASI05](agentic/top10/asi05.md "Unexpected Code Execution (RCE)") | [ASI06](agentic/top10/asi06.md "Memory & Context Poisoning") | [ASI07](agentic/top10/asi07.md "Insecure Inter-Agent Communication") | [ASI08](agentic/top10/asi08.md "Cascading Failures") | [ASI09](agentic/top10/asi09.md "Human-Agent Trust Exploitation") | [ASI10](agentic/top10/asi10.md "Rogue Agents") |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [DSGAI01](data-security/dsgai/dsgai01.md "Sensitive Data Leakage") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [DSGAI02](data-security/dsgai/dsgai02.md "Agent Identity & Credential Exposure") |  |  |  |  |  |  |  |  |  |  |  |  | <span class="dot"></span> |  |  |  |  |  |  |  |
| [DSGAI03](data-security/dsgai/dsgai03.md "Shadow AI & Unsanctioned Data Flows") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [DSGAI04](data-security/dsgai/dsgai04.md "Data, Model & Artifact Poisoning") |  |  | <span class="dot"></span> |  |  |  |  |  |  |  |  |  |  | <span class="dot"></span> |  |  |  |  |  |  |
| [DSGAI05](data-security/dsgai/dsgai05.md "Data Integrity & Validation Failures") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [DSGAI06](data-security/dsgai/dsgai06.md "Tool, Plugin & Agent Data Exchange Risks") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [DSGAI07](data-security/dsgai/dsgai07.md "Data Governance, Lifecycle & Classification for AI Systems") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [DSGAI08](data-security/dsgai/dsgai08.md "Non-Compliance & Regulatory Violations") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [DSGAI09](data-security/dsgai/dsgai09.md "Multimodal Capture & Cross-Channel Data Leakage") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [DSGAI10](data-security/dsgai/dsgai10.md "Synthetic Data, Anonymization & Transformation Pitfalls") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [DSGAI11](data-security/dsgai/dsgai11.md "Cross-Context & Multi-User Conversation Bleed") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [DSGAI12](data-security/dsgai/dsgai12.md "Unsafe Natural-Language Data Gateways (LLM-to-SQL/Graph)") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [DSGAI13](data-security/dsgai/dsgai13.md "Vector Store Platform Data Security") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [DSGAI14](data-security/dsgai/dsgai14.md "Excessive Telemetry & Monitoring Leakage") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [DSGAI15](data-security/dsgai/dsgai15.md "Over-Broad Context Windows & Prompt Over-Sharing") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [DSGAI16](data-security/dsgai/dsgai16.md "Endpoint & Browser Assistant Overreach") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [DSGAI17](data-security/dsgai/dsgai17.md "Data Availability & Resilience Failures in AI Pipelines") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [DSGAI18](data-security/dsgai/dsgai18.md "Inference & Data Reconstruction") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [DSGAI19](data-security/dsgai/dsgai19.md "Human-in-the-Loop & Labeler Overexposure") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [DSGAI20](data-security/dsgai/dsgai20.md "Model Exfiltration & IP Replication") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| [DSGAI21](data-security/dsgai/dsgai21.md "Disinformation & Integrity Attacks via Data Poisoning") |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

## MCP Top 10 → the other lists

The MCP Top 10 entries seldom cite the other lists by ID, so most links here are this guide's own mapping to the closest entries.

<span class="dot"></span> cited in the entry text &nbsp; <span class="dot dot--editorial"></span> editorial mapping (not from OWASP)

| MCP risk | LLM Top 10 (2025) | Agentic Top 10 | Agentic threats | Data security |
|---|---|---|---|---|
| [MCP01](mcp/top10/mcp01.md "Token Mismanagement & Secret Exposure") Token Mismanagement & Secret Exposure | <span class="dot dot--editorial"></span> [LLM02](llm/2025/llm02.md "Sensitive Information Disclosure") | <span class="dot dot--editorial"></span> [ASI03](agentic/top10/asi03.md "Identity and Privilege Abuse") | — | <span class="dot dot--editorial"></span> [DSGAI02](data-security/dsgai/dsgai02.md "Agent Identity & Credential Exposure") |
| [MCP02](mcp/top10/mcp02.md "Privilege Escalation via Scope Creep") Privilege Escalation via Scope Creep | <span class="dot dot--editorial"></span> [LLM06](llm/2025/llm06.md "Excessive Agency") | <span class="dot dot--editorial"></span> [ASI03](agentic/top10/asi03.md "Identity and Privilege Abuse") | <span class="dot dot--editorial"></span> [T3](agentic/threat-taxonomy.md#t3 "Privilege Compromise") | — |
| [MCP03](mcp/top10/mcp03.md "Tool Poisoning") Tool Poisoning | <span class="dot dot--editorial"></span> [LLM01](llm/2025/llm01.md "Prompt Injection") | <span class="dot dot--editorial"></span> [ASI02](agentic/top10/asi02.md "Tool Misuse and Exploitation")<br><span class="dot dot--editorial"></span> [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") | <span class="dot dot--editorial"></span> [T2](agentic/threat-taxonomy.md#t2 "Tool Misuse") | <span class="dot dot--editorial"></span> [DSGAI06](data-security/dsgai/dsgai06.md "Tool, Plugin & Agent Data Exchange Risks") |
| [MCP04](mcp/top10/mcp04.md "Software Supply Chain Attacks & Dependency Tampering") Software Supply Chain Attacks & Dependency Tampering | <span class="dot"></span> [LLM03](llm/2025/llm03.md "Supply Chain") | <span class="dot dot--editorial"></span> [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") | <span class="dot dot--editorial"></span> [T17](agentic/threat-taxonomy.md#t17 "Supply Chain Compromise") | — |
| [MCP05](mcp/top10/mcp05.md "Command Injection & Execution") Command Injection & Execution | <span class="dot dot--editorial"></span> [LLM05](llm/2025/llm05.md "Improper Output Handling") | <span class="dot dot--editorial"></span> [ASI05](agentic/top10/asi05.md "Unexpected Code Execution (RCE)") | <span class="dot dot--editorial"></span> [T11](agentic/threat-taxonomy.md#t11 "Unexpected RCE and Code Attacks") | — |
| [MCP06](mcp/top10/mcp06.md "Intent Flow Subversion") Intent Flow Subversion | <span class="dot"></span> [LLM01](llm/2025/llm01.md "Prompt Injection") | <span class="dot dot--editorial"></span> [ASI01](agentic/top10/asi01.md "Agent Goal Hijack") | <span class="dot dot--editorial"></span> [T6](agentic/threat-taxonomy.md#t6 "Intent Breaking & Goal Manipulation") | — |
| [MCP07](mcp/top10/mcp07.md "Insufficient Authentication & Authorization") Insufficient Authentication & Authorization | — | <span class="dot dot--editorial"></span> [ASI03](agentic/top10/asi03.md "Identity and Privilege Abuse")<br><span class="dot dot--editorial"></span> [ASI07](agentic/top10/asi07.md "Insecure Inter-Agent Communication") | <span class="dot dot--editorial"></span> [T9](agentic/threat-taxonomy.md#t9 "Identity Spoofing & Impersonation / Agent Identity Compromise") | — |
| [MCP08](mcp/top10/mcp08.md "Lack of Audit and Telemetry") Lack of Audit and Telemetry | — | — | <span class="dot dot--editorial"></span> [T8](agentic/threat-taxonomy.md#t8 "Repudiation & Untraceability") | <span class="dot dot--editorial"></span> [DSGAI14](data-security/dsgai/dsgai14.md "Excessive Telemetry & Monitoring Leakage") |
| [MCP09](mcp/top10/mcp09.md "Shadow MCP Servers") Shadow MCP Servers | — | <span class="dot dot--editorial"></span> [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") | — | <span class="dot dot--editorial"></span> [DSGAI03](data-security/dsgai/dsgai03.md "Shadow AI & Unsanctioned Data Flows") |
| [MCP10](mcp/top10/mcp10.md "Context Injection & Over-Sharing") Context Injection & Over-Sharing | <span class="dot dot--editorial"></span> [LLM02](llm/2025/llm02.md "Sensitive Information Disclosure") | <span class="dot dot--editorial"></span> [ASI06](agentic/top10/asi06.md "Memory & Context Poisoning") | <span class="dot dot--editorial"></span> [T1](agentic/threat-taxonomy.md#t1 "Memory Poisoning") | <span class="dot dot--editorial"></span> [DSGAI11](data-security/dsgai/dsgai11.md "Cross-Context & Multi-User Conversation Bleed")<br><span class="dot dot--editorial"></span> [DSGAI15](data-security/dsgai/dsgai15.md "Over-Broad Context Windows & Prompt Over-Sharing") |

<small>Editorial mapping, kept in `sources/catalog.yml` (`mcp_related`).</small>

## Agentic Skills Top 10 → other lists

IDs each entry cites in its own *OWASP Mapping* section (unqualified LLM IDs are read as the 2025 edition), plus the OWASP severity.

| Skills risk | Severity | Cites |
|---|---|---|
| [AST01](agentic/skills/ast01.md "Malicious Skills") Malicious Skills | Critical | [LLM01](llm/2025/llm01.md "Prompt Injection"), [LLM03](llm/2025/llm03.md "Supply Chain"), [AST03](agentic/skills/ast03.md "Over-Privileged Skills") |
| [AST02](agentic/skills/ast02.md "Supply Chain Compromise") Supply Chain Compromise | Critical | [LLM03](llm/2025/llm03.md "Supply Chain"), [AST08](agentic/skills/ast08.md "Poor Scanning") |
| [AST03](agentic/skills/ast03.md "Over-Privileged Skills") Over-Privileged Skills | High | [LLM01](llm/2025/llm01.md "Prompt Injection"), [LLM09](llm/2025/llm09.md "Misinformation") |
| [AST04](agentic/skills/ast04.md "Insecure Metadata") Insecure Metadata | High | [LLM04](llm/2025/llm04.md "Data and Model Poisoning") |
| [AST05](agentic/skills/ast05.md "Untrusted External Instructions") Untrusted External Instructions | High | [LLM01](llm/2025/llm01.md "Prompt Injection"), [LLM03](llm/2025/llm03.md "Supply Chain") |
| [AST06](agentic/skills/ast06.md "Weak Isolation") Weak Isolation | High | [LLM08](llm/2025/llm08.md "Vector and Embedding Weaknesses") |
| [AST07](agentic/skills/ast07.md "Update Drift") Update Drift | Medium | [LLM03](llm/2025/llm03.md "Supply Chain") |
| [AST08](agentic/skills/ast08.md "Poor Scanning") Poor Scanning | Medium | [LLM02](llm/2025/llm02.md "Sensitive Information Disclosure") |
| [AST09](agentic/skills/ast09.md "No Governance") No Governance | Medium | [LLM09](llm/2025/llm09.md "Misinformation") |
| [AST10](agentic/skills/ast10.md "Cross-Platform Reuse") Cross-Platform Reuse | Medium | [LLM03](llm/2025/llm03.md "Supply Chain"), [AST01](agentic/skills/ast01.md "Malicious Skills"), [AST02](agentic/skills/ast02.md "Supply Chain Compromise"), [AST03](agentic/skills/ast03.md "Over-Privileged Skills"), [AST08](agentic/skills/ast08.md "Poor Scanning"), [AST09](agentic/skills/ast09.md "No Governance") |

## Mapping table from the Agentic Top 10 (Appendix A)

| ASI | LLM Top 10 (2025) | Agentic threats (T&M) | AIVSS core risk |
|---|---|---|---|
| [ASI01](agentic/top10/asi01.md "Agent Goal Hijack") Agent Goal Hijack | LLM01:2025Prompt Injection · LLM06:2025 Excessive Agency | T6 Goal Manipulation · T7 Misaligned & Deceptive Behaviors | Agent Goal & Instruction Manipulation |
| [ASI02](agentic/top10/asi02.md "Tool Misuse and Exploitation") Tool Misuse & Exploitation | LLM06:2025 Excessive Agency | T2 Tool Misuse · T4 Resource Overload · T16 Insecure Inter-Agent Protocol Abuse | Agentic AI Tool Misuse |
| [ASI03](agentic/top10/asi03.md "Identity and Privilege Abuse") Identity & Privilege Abuse | LLM01:2025 Prompt Injection · LLM06:2025 Excessive Agency · LLM02:2025 Sensitive Info Disclosure | T3 Privilege Compromise | Agent Access Control Violation |
| [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") Agentic Supply Chain Vulnerabilities | LLM03:2025 Supply Chain Vulnerabilities | T17 Supply Chain Compromise · T2 Tool Misuse · T11 Unexpected RCE · T12 Agent Comm Poisoning · T13 Rogue Agent · T16 Insecure Inter-Agent Protocol Abuse | Agent Supply Chain & Dependency Attacks |
| [ASI05](agentic/top10/asi05.md "Unexpected Code Execution (RCE)") Unexpected Code Execution (RCE) | LLM01:2025 Prompt Injection · LLM05 Improper Output Handling | T11 Unexpected RCE & Code Attacks | Insecure Agent Critical Systems Interaction |
| [ASI06](agentic/top10/asi06.md "Memory & Context Poisoning") Memory & Context Poisoning | LLM01:2025 Prompt Injection · LLM04:2025 Data & Model Poisoning · LLM08:2025 Vector & Embedding Weaknesses | T1 Memory Poisoning · T4 Memory Overload · T6 Broken Goals · T12 Shared Memory Poisoning | Memory Use & Contextual Awareness |
| [ASI07](agentic/top10/asi07.md "Insecure Inter-Agent Communication") Insecure Inter-Agent Communication | LLM02:2025 Sensitive Information Disclosure · LLM06:2025 Excessive Agency | T12 Agent Communication Poisoning · T16 Insecure Inter-Agent Protocol Abuse | Agent Memory & Context Manipulation |
| [ASI08](agentic/top10/asi08.md "Cascading Failures") Cascading Failures | LLM01:2025 Prompt Injection · LLM04 Data & Model Poisoning · LLM06:2025 Excessive Agency | T5 Cascading Hallucination Attacks · T8 Repudiation & Untraceability | Agent Cascading Failures |
| [ASI09](agentic/top10/asi09.md "Human-Agent Trust Exploitation") Human-Agent Trust Exploitation | LLM01:2025 Prompt Injection · LLM05:2025 Improper Output Handling · LLM06:2025 Excessive Agency · LLM09 Misinformation | T7 Misaligned & Deceptive Behaviors · T8 Repudiation & Untraceability · T10 Overwhelming Human in the Loop | Agent Untraceability / Human Manipulation |
| [ASI10](agentic/top10/asi10.md "Rogue Agents") Rogue Agents | LLM02:2025 Sensitive Information Disclosure, LLM09:2025 Misinformation / Threats & Mitigations NHI Risk ID / Title Mapped ASI Top 10 Entries | T13 Rogue Agents in Multi-Agent Systems · T14 Human Attacks on Multi-Agent Systems · T15 Human Manipulation Core Risk Alignment | Behavioral Integrity (BI) · Operational Security (OS) · Compliance Violations (CV) |

!!! quote "Source"
    Extracted from **[OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)** ([PDF](https://genai.owasp.org/download/52117/)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
