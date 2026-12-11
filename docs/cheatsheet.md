---
title: 'Cheat sheet: every OWASP AI Top 10 on one page'
description: All OWASP GenAI risk lists side by side.
---

# :material-table-large: Cheat sheet — all the lists on one page

| # | LLM 2026 | LLM 2025 | Agentic 2026 | LLM 2023 |
|---|---|---|---|---|
| **1** | [LLM01 Prompt Injection](llm/2026/llm01.md) | [LLM01 Prompt Injection](llm/2025/llm01.md) | [ASI01 Agent Goal Hijack](agentic/top10/asi01.md) | [LLM01 Prompt Injection](llm/2023/llm01.md) |
| **2** | [LLM02 Sensitive Information Disclosure](llm/2026/llm02.md) | [LLM02 Sensitive Information Disclosure](llm/2025/llm02.md) | [ASI02 Tool Misuse and Exploitation](agentic/top10/asi02.md) | [LLM02 Insecure Output Handling](llm/2023/llm02.md) |
| **3** | [LLM03 Excessive Agency](llm/2026/llm03.md) | [LLM03 Supply Chain](llm/2025/llm03.md) | [ASI03 Identity and Privilege Abuse](agentic/top10/asi03.md) | [LLM03 Training Data Poisoning](llm/2023/llm03.md) |
| **4** | [LLM04 Supply Chain](llm/2026/llm04.md) | [LLM04 Data and Model Poisoning](llm/2025/llm04.md) | [ASI04 Agentic Supply Chain Vulnerabilities](agentic/top10/asi04.md) | [LLM04 Model Denial of Service](llm/2023/llm04.md) |
| **5** | [LLM05 Data and Model Poisoning](llm/2026/llm05.md) | [LLM05 Improper Output Handling](llm/2025/llm05.md) | [ASI05 Unexpected Code Execution (RCE)](agentic/top10/asi05.md) | [LLM05 Supply Chain Vulnerabilities](llm/2023/llm05.md) |
| **6** | [LLM06 Unbounded Consumption](llm/2026/llm06.md) | [LLM06 Excessive Agency](llm/2025/llm06.md) | [ASI06 Memory & Context Poisoning](agentic/top10/asi06.md) | [LLM06 Sensitive Information Disclosure](llm/2023/llm06.md) |
| **7** | [LLM07 Misinformation](llm/2026/llm07.md) | [LLM07 System Prompt Leakage](llm/2025/llm07.md) | [ASI07 Insecure Inter-Agent Communication](agentic/top10/asi07.md) | [LLM07 Insecure Plugin Design](llm/2023/llm07.md) |
| **8** | [LLM08 Hidden Context Exposure](llm/2026/llm08.md) | [LLM08 Vector and Embedding Weaknesses](llm/2025/llm08.md) | [ASI08 Cascading Failures](agentic/top10/asi08.md) | [LLM08 Excessive Agency](llm/2023/llm08.md) |
| **9** | [LLM09 Vector and Embedding Weaknesses](llm/2026/llm09.md) | [LLM09 Misinformation](llm/2025/llm09.md) | [ASI09 Human-Agent Trust Exploitation](agentic/top10/asi09.md) | [LLM09 Overreliance](llm/2023/llm09.md) |
| **10** | [LLM10 Improper Output Handling](llm/2026/llm10.md) | [LLM10 Unbounded Consumption](llm/2025/llm10.md) | [ASI10 Rogue Agents](agentic/top10/asi10.md) | [LLM10 Model Theft](llm/2023/llm10.md) |

## GenAI Data Security risks (DSGAI 2026)

<div class="grid cards compact" markdown>

-   [DSGAI01 Sensitive Data Leakage](data-security/dsgai/dsgai01.md)
-   [DSGAI02 Agent Identity & Credential Exposure](data-security/dsgai/dsgai02.md)
-   [DSGAI03 Shadow AI & Unsanctioned Data Flows](data-security/dsgai/dsgai03.md)
-   [DSGAI04 Data, Model & Artifact Poisoning](data-security/dsgai/dsgai04.md)
-   [DSGAI05 Data Integrity & Validation Failures](data-security/dsgai/dsgai05.md)
-   [DSGAI06 Tool, Plugin & Agent Data Exchange Risks](data-security/dsgai/dsgai06.md)
-   [DSGAI07 Data Governance, Lifecycle & Classification for AI Systems](data-security/dsgai/dsgai07.md)
-   [DSGAI08 Non-Compliance & Regulatory Violations](data-security/dsgai/dsgai08.md)
-   [DSGAI09 Multimodal Capture & Cross-Channel Data Leakage](data-security/dsgai/dsgai09.md)
-   [DSGAI10 Synthetic Data, Anonymization & Transformation Pitfalls](data-security/dsgai/dsgai10.md)
-   [DSGAI11 Cross-Context & Multi-User Conversation Bleed](data-security/dsgai/dsgai11.md)
-   [DSGAI12 Unsafe Natural-Language Data Gateways (LLM-to-SQL/Graph)](data-security/dsgai/dsgai12.md)
-   [DSGAI13 Vector Store Platform Data Security](data-security/dsgai/dsgai13.md)
-   [DSGAI14 Excessive Telemetry & Monitoring Leakage](data-security/dsgai/dsgai14.md)
-   [DSGAI15 Over-Broad Context Windows & Prompt Over-Sharing](data-security/dsgai/dsgai15.md)
-   [DSGAI16 Endpoint & Browser Assistant Overreach](data-security/dsgai/dsgai16.md)
-   [DSGAI17 Data Availability & Resilience Failures in AI Pipelines](data-security/dsgai/dsgai17.md)
-   [DSGAI18 Inference & Data Reconstruction](data-security/dsgai/dsgai18.md)
-   [DSGAI19 Human-in-the-Loop & Labeler Overexposure](data-security/dsgai/dsgai19.md)
-   [DSGAI20 Model Exfiltration & IP Replication](data-security/dsgai/dsgai20.md)
-   [DSGAI21 Disinformation & Integrity Attacks via Data Poisoning](data-security/dsgai/dsgai21.md)

</div>

## OWASP Agentic Skills Top 10 (2026)

<div class="grid cards compact" markdown>

-   [AST01 Malicious Skills](agentic/skills/ast01.md) <small>Critical</small>
-   [AST02 Supply Chain Compromise](agentic/skills/ast02.md) <small>Critical</small>
-   [AST03 Over-Privileged Skills](agentic/skills/ast03.md) <small>High</small>
-   [AST04 Insecure Metadata](agentic/skills/ast04.md) <small>High</small>
-   [AST05 Untrusted External Instructions](agentic/skills/ast05.md) <small>High</small>
-   [AST06 Weak Isolation](agentic/skills/ast06.md) <small>High</small>
-   [AST07 Update Drift](agentic/skills/ast07.md) <small>Medium</small>
-   [AST08 Poor Scanning](agentic/skills/ast08.md) <small>Medium</small>
-   [AST09 No Governance](agentic/skills/ast09.md) <small>Medium</small>
-   [AST10 Cross-Platform Reuse](agentic/skills/ast10.md) <small>Medium</small>

</div>

## OWASP MCP Top 10 (2025, beta)

<div class="grid cards compact" markdown>

-   [MCP01 Token Mismanagement & Secret Exposure](mcp/top10/mcp01.md)
-   [MCP02 Privilege Escalation via Scope Creep](mcp/top10/mcp02.md)
-   [MCP03 Tool Poisoning](mcp/top10/mcp03.md)
-   [MCP04 Software Supply Chain Attacks & Dependency Tampering](mcp/top10/mcp04.md)
-   [MCP05 Command Injection & Execution](mcp/top10/mcp05.md)
-   [MCP06 Intent Flow Subversion](mcp/top10/mcp06.md)
-   [MCP07 Insufficient Authentication & Authorization](mcp/top10/mcp07.md)
-   [MCP08 Lack of Audit and Telemetry](mcp/top10/mcp08.md)
-   [MCP09 Shadow MCP Servers](mcp/top10/mcp09.md)
-   [MCP10 Context Injection & Over-Sharing](mcp/top10/mcp10.md)

</div>

## OWASP Machine Learning Security Top 10 (2023)

| ID | Risk |
|---|---|
| ML01:2023 | [Input Manipulation Attack](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML01_2023-Input_Manipulation_Attack) |
| ML02:2023 | [Data Poisoning Attack](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML02_2023-Data_Poisoning_Attack) |
| ML03:2023 | [Model Inversion Attack](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML03_2023-Model_Inversion_Attack) |
| ML04:2023 | [Membership Inference Attack](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML04_2023-Membership_Inference_Attack) |
| ML05:2023 | [Model Theft](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML05_2023-Model_Theft) |
| ML06:2023 | [AI Supply Chain Attacks](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML06_2023-AI_Supply_Chain_Attacks) |
| ML07:2023 | [Transfer Learning Attack](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML07_2023-Transfer_Learning_Attack) |
| ML08:2023 | [Model Skewing](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML08_2023-Model_Skewing) |
| ML09:2023 | [Output Integrity Attack](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML09_2023-Output_Integrity_Attack) |
| ML10:2023 | [Model Poisoning](https://owasp.org/www-project-machine-learning-security-top-10/docs/ML10_2023-Model_Poisoning) |

<small>Source: [OWASP ML Security Top 10](https://owasp.org/www-project-machine-learning-security-top-10/) (web project, not part of the PDF extraction).</small>
