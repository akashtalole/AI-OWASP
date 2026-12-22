---
title: OWASP AI risks across compliance frameworks
description: How the OWASP LLM, Agentic, Agentic Skills and GenAI Data Security risks map to NIST AI RMF, ISO/IEC 42001, the EU AI Act, SOC 2 and more.
---

# :material-scale-balance: OWASP AI risks across compliance frameworks

<p class="lead" style="--accent:#f08c00">The [OWASP GenAI Security Project Crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0 maps 51 OWASP risks to 26 frameworks in 3782 mappings. Use it to answer several frameworks with one control, and to see gaps.</p>

!!! warning "Most mappings are proposals"
    Only 328 of the 3782 mappings (all of them to OWASP AISVS) have been signed off by a named reviewer; the rest are unreviewed. ISO, SOC 2, PCI DSS, AIUC-1, ISA/IEC 62443 and CIS controls appear as ids only, as the crosswalk's licence rules require; follow the framework link for their wording.

[:material-view-dashboard-variant-outline: Explore and export every mapping](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks){ .md-button .md-button--primary }

## Coverage by framework

How many risks in each OWASP list a framework has at least one control for.

| Framework | Category | LLM 2026 | Agentic 2026 | Skills 2026 | Data 2026 | Mappings | Reviewed |
|---|---|---:|---:|---:|---:|---:|---:|
| [ENISA Multilayer Framework](https://www.enisa.europa.eu/publications/multilayer-framework-for-good-cybersecurity-practices-for-ai) | AI governance | 10/10 | 10/10 | 0/10 | 21/21 | 164 | — |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) <small>ids only</small> | AI governance | 10/10 | 10/10 | 0/10 | 21/21 | 164 | — |
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | AI governance | 10/10 | 10/10 | 0/10 | 21/21 | 164 | — |
| [AIUC-1](https://www.aiuc-1.com/) <small>ids only</small> | AI governance | 10/10 | 10/10 | 0/10 | 21/21 | 147 | — |
| [CoSAI](https://www.coalitionforsecureai.org/) | AI governance | 10/10 | 10/10 | 0/10 | 21/21 | 127 | — |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | Regulation | 10/10 | 10/10 | 0/10 | 21/21 | 124 | — |
| [EU AI Act Code of Practice](https://code-of-practice.ai/) | Regulation | 10/10 | 10/10 | 0/10 | 21/21 | 123 | — |
| [ISO/IEC 27001:2022](https://www.iso.org/standard/82875.html) <small>ids only</small> | Information security | 10/10 | 10/10 | 0/10 | 21/21 | 167 | — |
| [PCI DSS v4.0](https://www.pcisecuritystandards.org/document_library/) <small>ids only</small> | Information security | 10/10 | 10/10 | 0/10 | 21/21 | 166 | — |
| [NIST CSF 2.0](https://www.nist.gov/cyberframework) | Information security | 10/10 | 10/10 | 0/10 | 21/21 | 164 | — |
| [CIS Controls v8.1](https://www.cisecurity.org/controls) <small>ids only</small> | Information security | 10/10 | 10/10 | 0/10 | 21/21 | 138 | — |
| [SOC 2](https://www.aicpa-cima.com/resources/landing/2017-trust-services-criteria) <small>ids only</small> | Certification and assurance | 10/10 | 10/10 | 0/10 | 21/21 | 168 | — |
| [FedRAMP](https://www.fedramp.gov/) | Certification and assurance | 10/10 | 10/10 | 0/10 | 21/21 | 148 | — |
| [DORA](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32022R2554) | Financial sector | 10/10 | 10/10 | 0/10 | 21/21 | 147 | — |
| [OWASP AISVS 1.01](https://owasp.org/www-project-artificial-intelligence-security-verification-standard-aisvs-docs/) | Application security | 10/10 | 10/10 | 0/10 | 21/21 | 328 | 328 |
| [OWASP SAMM v2.0](https://owaspsamm.org/model/) | Application security | 10/10 | 10/10 | 0/10 | 21/21 | 180 | — |
| [OWASP ASVS 5.0.0](https://owasp.org/projects/asvs) | Application security | 10/10 | 10/10 | 0/10 | 21/21 | 151 | — |
| [NIST SP 800-218A](https://doi.org/10.6028/NIST.SP.800-218A) | Application security | 10/10 | 10/10 | 0/10 | 21/21 | 136 | — |
| [CWE/CVE](https://cwe.mitre.org/) | Application security | 10/10 | 10/10 | 0/10 | 21/21 | 130 | — |
| [MITRE ATLAS](https://atlas.mitre.org) | Threat models | 10/10 | 10/10 | 0/10 | 21/21 | 117 | — |
| [STRIDE](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats) | Threat models | 10/10 | 0/10 | 0/10 | 0/21 | 22 | — |
| [OWASP NHI Top 10](https://owasp.org/www-project-non-human-identities-top-10/) | Identity | 10/10 | 10/10 | 0/10 | 21/21 | 119 | — |
| [OWASP AI Testing Guide](https://owasp.org/www-project-ai-security-and-privacy-guide/) | Testing | 10/10 | 10/10 | 0/10 | 0/21 | 60 | — |
| [MAESTRO](https://cloudsecurityalliance.org/blog/2025/02/06/agentic-ai-threat-modeling-framework-maestro) | Architecture | 10/10 | 10/10 | 10/10 | 21/21 | 156 | — |
| [ISA/IEC 62443](https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards) <small>ids only</small> | OT and ICS | 10/10 | 10/10 | 0/10 | 21/21 | 144 | — |
| [NIST SP 800-82 Rev 3](https://csrc.nist.gov/pubs/sp/800/82/r3/final) | OT and ICS | 10/10 | 10/10 | 0/10 | 13/21 | 128 | — |

## Key AI frameworks for each risk

The four frameworks AI governance teams are asked about most. Each risk page in this guide shows the same table.

### LLM 2026

| Risk | AI RMF | ISO 42001 | EU AI Act | ATLAS |
|---|---|---|---|---|
| [LLM01 Prompt Injection](../llm/2026/llm01.md) | `GV-1.7` `MP-2.3` `MS-2.5` `MG-2.2` | `A.6.2.3` `A.6.2.6` `A.6.2.8` `6.1` | `Art. 9` `Art. 15` `Art. 55(1)(b)` | [`AML.T0051.000`](https://atlas.mitre.org/techniques/AML.T0051.000) [`AML.T0051.001`](https://atlas.mitre.org/techniques/AML.T0051.001) [`AML.T0054`](https://atlas.mitre.org/techniques/AML.T0054) |
| [LLM02 Sensitive Information Disclosure](../llm/2026/llm02.md) | `GV-1.6` `MP-2.3` `MS-2.6` `MG-2.4` | `A.7.2` `A.7.3` `A.6.2.3` `A.5.2` | `Art. 10` `Art. 13` `Art. 17` `Art. 53(1)(a)` | [`AML.T0057`](https://atlas.mitre.org/techniques/AML.T0057) [`AML.T0024`](https://atlas.mitre.org/techniques/AML.T0024) |
| [LLM03 Excessive Agency](../llm/2026/llm03.md) | `GV-1.7` `MP-2.3` `MS-2.5` `MG-2.2` | `A.6.1.2` `A.6.2.3` `A.5.2` `5` | `Art. 9` `Art. 14` `Art. 29` | [`AML.T0053`](https://atlas.mitre.org/techniques/AML.T0053) [`AML.T0126`](https://atlas.mitre.org/techniques/AML.T0126) |
| [LLM04 Supply Chain](../llm/2026/llm04.md) | `GV-1.6` `MP-5.1` `MS-2.5` `MG-3.2` | `A.10.1` `A.10.2` `A.6.1.2` `A.7.2` | `Art. 9` `Art. 17` `Art. 25` `Art. 53(1)(a)` | [`AML.T0056`](https://atlas.mitre.org/techniques/AML.T0056) [`AML.T0048`](https://atlas.mitre.org/techniques/AML.T0048) [`AML.T0018`](https://atlas.mitre.org/techniques/AML.T0018) |
| [LLM05 Data and Model Poisoning](../llm/2026/llm05.md) | `MP-2.3` `MS-2.5` `MS-3.3` `MG-2.2` | `A.7.2` `A.7.3` `A.6.2.3` `A.6.2.6` | `Art. 9` `Art. 10` `Art. 15` `Art. 55(1)(b)` | [`AML.T0070`](https://atlas.mitre.org/techniques/AML.T0070) [`AML.T0018`](https://atlas.mitre.org/techniques/AML.T0018) [`AML.T0024.001`](https://atlas.mitre.org/techniques/AML.T0024.001) |
| [LLM06 Unbounded Consumption](../llm/2026/llm06.md) | `MS-2.5` `MG-2.2` `MG-3.2` `GV-1.7` | `A.6.2.3` `A.6.2.8` `6.1` `9` | `Art. 9` `Art. 15` `Art. 17` | [`AML.T0029`](https://atlas.mitre.org/techniques/AML.T0029) [`AML.T0034`](https://atlas.mitre.org/techniques/AML.T0034) |
| [LLM07 Misinformation](../llm/2026/llm07.md) | `GV-1.7` `MS-2.6` `MS-4.1` `MG-2.4` | `A.5.2` `A.6.2.8` `A.8.1` `A.9.1` | `Art. 13` `Art. 50` `Art. 55(1)(a)` | [`AML.T0045`](https://atlas.mitre.org/techniques/AML.T0045) [`AML.T0047`](https://atlas.mitre.org/techniques/AML.T0047) |
| [LLM08 Hidden Context Exposure](../llm/2026/llm08.md) | `GV-1.6` `MS-2.6` `MG-2.4` `MP-2.3` | `A.7.3` `A.6.2.3` `A.8.1` `7` | `Art. 13` `Art. 17` `Art. 53(1)(b)` | [`AML.T0056`](https://atlas.mitre.org/techniques/AML.T0056) [`AML.T0051.000`](https://atlas.mitre.org/techniques/AML.T0051.000) |
| [LLM09 Vector and Embedding Weaknesses](../llm/2026/llm09.md) | `MS-2.5` `MS-3.3` `MG-2.2` `MP-2.3` | `A.7.2` `A.7.3` `A.6.2.6` `A.10.1` | `Art. 9` `Art. 10` `Art. 15` | [`AML.T0066`](https://atlas.mitre.org/techniques/AML.T0066) [`AML.T0025`](https://atlas.mitre.org/techniques/AML.T0025) |
| [LLM10 Improper Output Handling](../llm/2026/llm10.md) | `MS-2.5` `MS-2.6` `MG-2.2` `GV-1.7` | `A.6.2.3` `A.6.2.6` `A.9.1` `8` | `Art. 9` `Art. 15` `Art. 17` | [`AML.T0037`](https://atlas.mitre.org/techniques/AML.T0037) [`AML.T0040`](https://atlas.mitre.org/techniques/AML.T0040) |

### Agentic 2026

| Risk | AI RMF | ISO 42001 | EU AI Act | ATLAS |
|---|---|---|---|---|
| [ASI01 Agent Goal Hijack](../agentic/top10/asi01.md) | `GV-1.7` `MP-2.3` `MS-2.5` `MG-2.2` | `A.6.2.3` `A.6.2.6` `A.5.2` `6.1` | `Art. 9` `Art. 14` `Art. 15` | [`AML.T0051.000`](https://atlas.mitre.org/techniques/AML.T0051.000) [`AML.T0051.001`](https://atlas.mitre.org/techniques/AML.T0051.001) [`AML.T0054`](https://atlas.mitre.org/techniques/AML.T0054) |
| [ASI02 Tool Misuse and Exploitation](../agentic/top10/asi02.md) | `GV-1.7` `MP-5.1` `MS-2.5` `MG-2.2` | `A.6.1.2` `A.6.2.3` `A.5.2` `A.10.1` | `Art. 9` `Art. 14` `Art. 15` | [`AML.T0037`](https://atlas.mitre.org/techniques/AML.T0037) [`AML.T0053`](https://atlas.mitre.org/techniques/AML.T0053) [`AML.T0126`](https://atlas.mitre.org/techniques/AML.T0126) |
| [ASI03 Identity and Privilege Abuse](../agentic/top10/asi03.md) | `GV-1.6` `MP-2.3` `MS-2.5` `MG-2.2` | `A.6.2.3` `A.7.3` `7` `A.10.1` | `Art. 9` `Art. 15` `Art. 17` | [`AML.T0012`](https://atlas.mitre.org/techniques/AML.T0012) [`AML.T0024`](https://atlas.mitre.org/techniques/AML.T0024) |
| [ASI04 Agentic Supply Chain Vulnerabilities](../agentic/top10/asi04.md) | `GV-1.6` `MP-5.1` `MS-2.5` `MG-3.2` | `A.10.1` `A.10.2` `A.6.2.3` `A.7.2` | `Art. 9` `Art. 17` `Art. 25` | [`AML.T0056`](https://atlas.mitre.org/techniques/AML.T0056) [`AML.T0048`](https://atlas.mitre.org/techniques/AML.T0048) [`AML.T0018`](https://atlas.mitre.org/techniques/AML.T0018) |
| [ASI05 Unexpected Code Execution (RCE)](../agentic/top10/asi05.md) | `GV-1.7` `MP-2.3` `MS-2.5` `MG-2.2` | `A.6.2.3` `A.6.2.6` `A.5.2` `6.1` | `Art. 9` `Art. 15` `Art. 17` | [`AML.T0040`](https://atlas.mitre.org/techniques/AML.T0040) [`AML.T0054`](https://atlas.mitre.org/techniques/AML.T0054) [`AML.T0037`](https://atlas.mitre.org/techniques/AML.T0037) |
| [ASI06 Memory & Context Poisoning](../agentic/top10/asi06.md) | `GV-1.6` `MP-2.3` `MS-2.5` `MG-2.4` | `A.7.2` `A.7.3` `A.6.2.3` `A.6.2.8` | `Art. 10` `Art. 15` `Art. 17` | [`AML.T0070`](https://atlas.mitre.org/techniques/AML.T0070) [`AML.T0066`](https://atlas.mitre.org/techniques/AML.T0066) [`AML.T0020`](https://atlas.mitre.org/techniques/AML.T0020) |
| [ASI07 Insecure Inter-Agent Communication](../agentic/top10/asi07.md) | `GV-1.6` `MP-5.1` `MS-2.5` `MG-2.2` | `A.6.2.3` `A.6.2.6` `A.10.1` `8` | `Art. 9` `Art. 15` `Art. 17` | [`AML.T0006.002`](https://atlas.mitre.org/techniques/AML.T0006.002) [`AML.T0012`](https://atlas.mitre.org/techniques/AML.T0012) [`AML.T0024`](https://atlas.mitre.org/techniques/AML.T0024) |
| [ASI08 Cascading Failures](../agentic/top10/asi08.md) | `MP-4.1` `MS-2.5` `MG-2.2` `MG-3.2` | `A.6.2.3` `A.6.2.8` `6.1` `9` | `Art. 9` `Art. 14` `Art. 15` | [`AML.T0029`](https://atlas.mitre.org/techniques/AML.T0029) [`AML.T0034`](https://atlas.mitre.org/techniques/AML.T0034) [`AML.T0049`](https://atlas.mitre.org/techniques/AML.T0049) |
| [ASI09 Human-Agent Trust Exploitation](../agentic/top10/asi09.md) | `GV-1.7` `MS-2.6` `MS-4.1` `MG-2.4` | `A.5.2` `A.8.1` `A.9.1` `5` | `Art. 13` `Art. 14` `Art. 50` | [`AML.T0045`](https://atlas.mitre.org/techniques/AML.T0045) [`AML.T0047`](https://atlas.mitre.org/techniques/AML.T0047) [`AML.T0052.000`](https://atlas.mitre.org/techniques/AML.T0052.000) |
| [ASI10 Rogue Agents](../agentic/top10/asi10.md) | `GV-1.7` `MP-2.3` `MS-2.5` `MG-2.2` | `A.6.2.3` `A.6.2.8` `A.6.1.2` `9` | `Art. 9` `Art. 14` `Art. 15` `Art. 17` | [`AML.T0054`](https://atlas.mitre.org/techniques/AML.T0054) [`AML.T0053`](https://atlas.mitre.org/techniques/AML.T0053) [`AML.T0049`](https://atlas.mitre.org/techniques/AML.T0049) |

### Skills 2026

| Risk | AI RMF | ISO 42001 | EU AI Act | ATLAS |
|---|---|---|---|---|
| [AST01 Malicious Skills](../agentic/skills/ast01.md) | — | — | — | — |
| [AST02 Supply Chain Compromise](../agentic/skills/ast02.md) | — | — | — | — |
| [AST03 Over-Privileged Skills](../agentic/skills/ast03.md) | — | — | — | — |
| [AST04 Insecure Metadata](../agentic/skills/ast04.md) | — | — | — | — |
| [AST05 Untrusted External Instructions](../agentic/skills/ast05.md) | — | — | — | — |
| [AST06 Weak Isolation](../agentic/skills/ast06.md) | — | — | — | — |
| [AST07 Update Drift](../agentic/skills/ast07.md) | — | — | — | — |
| [AST08 Poor Scanning](../agentic/skills/ast08.md) | — | — | — | — |
| [AST09 No Governance](../agentic/skills/ast09.md) | — | — | — | — |
| [AST10 Cross-Platform Reuse](../agentic/skills/ast10.md) | — | — | — | — |

### Data 2026

| Risk | AI RMF | ISO 42001 | EU AI Act | ATLAS |
|---|---|---|---|---|
| [DSGAI01 Sensitive Data Leakage](../data-security/dsgai/dsgai01.md) | `GV-1.6` `MP-2.3` `MS-2.6` `MG-2.4` | `A.7.2` `A.7.3` `A.6.2.3` `A.5.2` | `Art. 10` `Art. 15` `Art. 53(1)(a)` | `AML.T0024` `AML.T0024.000` `AML.T0025` |
| [DSGAI02 Agent Identity & Credential Exposure](../data-security/dsgai/dsgai02.md) | `GV-1.6` `MP-2.3` `MS-2.5` `MG-2.2` | `A.6.2.3` `A.6.1.2` `A.3.3` `5` | `Art. 9` `Art. 15` `Art. 17` | `AML.T0016` `AML.T0024` `AML.T0049` |
| [DSGAI03 Shadow AI & Unsanctioned Data Flows](../data-security/dsgai/dsgai03.md) | `GV-1.7` `MP-3.5` `MS-2.6` `MG-2.4` | `A.2.2` `A.9.1` `A.10.1` `4` | `Art. 9` `Art. 25` `Art. 29` | `AML.T0016` `AML.T0049` `AML.T0036` |
| [DSGAI04 Data, Model & Artifact Poisoning](../data-security/dsgai/dsgai04.md) | `MP-2.3` `MS-2.5` `MS-3.3` `MG-2.2` | `A.7.2` `A.7.3` `A.6.2.6` `A.6.1.2` | `Art. 10` `Art. 15` `Art. 55(1)(b)` | `AML.T0020` `AML.T0018` `AML.T0043` |
| [DSGAI05 Data Integrity & Validation Failures](../data-security/dsgai/dsgai05.md) | `MS-2.5` `MS-3.3` `MG-2.2` `MP-2.3` | `A.7.2` `A.7.3` `A.6.2.3` `8` | `Art. 9` `Art. 15` `Art. 17` | `AML.T0020` `AML.T0018` `AML.T0043` |
| [DSGAI06 Tool, Plugin & Agent Data Exchange Risks](../data-security/dsgai/dsgai06.md) | `GV-1.6` `MP-5.1` `MS-2.5` `MG-3.2` | `A.10.1` `A.10.2` `A.6.1.2` `A.7.2` | `Art. 9` `Art. 25` `Art. 53(1)(a)` | `AML.T0049` `AML.T0036` `AML.T0024` |
| [DSGAI07 Data Governance, Lifecycle & Classification for AI Systems](../data-security/dsgai/dsgai07.md) | `GV-1.6` `MP-1.6` `MS-3.3` `MG-3.2` | `A.7.2` `A.7.3` `A.2.2` `6.1` | `Art. 10` `Art. 17` `Art. 53(1)(a)` | `AML.T0024` `AML.T0024.000` `AML.T0036` |
| [DSGAI08 Non-Compliance & Regulatory Violations](../data-security/dsgai/dsgai08.md) | `GV-1.6` `GV-4.2` `MS-2.6` `MG-2.4` | `A.2.2` `A.8.1` `4.2` `6.1` | `Art. 9` `Art. 17` `Art. 72` | `AML.T0036` `AML.T0049` `AML.T0024` |
| [DSGAI09 Multimodal Capture & Cross-Channel Data Leakage](../data-security/dsgai/dsgai09.md) | `GV-1.6` `MP-2.3` `MS-2.6` `MG-2.4` | `A.7.2` `A.6.2.3` `A.5.2` `8` | `Art. 10` `Art. 15` `Art. 53(1)(a)` | `AML.T0025` `AML.T0024` `AML.T0024.000` |
| [DSGAI10 Synthetic Data, Anonymization & Transformation Pitfalls](../data-security/dsgai/dsgai10.md) | `GV-1.6` `MS-2.6` `MS-3.3` `MG-3.2` | `A.7.2` `A.5.2` `A.7.3` `6.1` | `Art. 10` `Art. 53(1)(a)` | `AML.T0024.000` `AML.T0025` `AML.T0024` |
| [DSGAI11 Cross-Context & Multi-User Conversation Bleed](../data-security/dsgai/dsgai11.md) | `MP-2.3` `MS-2.5` `MS-2.6` `MG-2.2` | `A.7.2` `A.6.2.3` `A.6.2.6` `8` | `Art. 10` `Art. 15` `Art. 17` | `AML.T0024` `AML.T0025` `AML.T0049` |
| [DSGAI12 Unsafe Natural-Language Data Gateways (LLM-to-SQL/Graph)](../data-security/dsgai/dsgai12.md) | `MP-2.3` `MS-2.5` `MG-2.2` `GV-1.7` | `A.6.2.3` `A.6.2.6` `A.7.2` `A.9.1` | `Art. 9` `Art. 14` `Art. 15` `Art. 17` | `AML.T0049` `AML.T0036` `AML.T0024` |
| [DSGAI13 Vector Store Platform Data Security](../data-security/dsgai/dsgai13.md) | `MP-2.3` `MS-2.5` `MS-3.3` `MG-2.2` | `A.7.2` `A.7.3` `A.6.1.2` `A.10.1` | `Art. 9` `Art. 15` `Art. 17` | `AML.T0025` `AML.T0024` `AML.T0020` |
| [DSGAI14 Excessive Telemetry & Monitoring Leakage](../data-security/dsgai/dsgai14.md) | `GV-1.6` `MP-2.3` `MS-2.6` `MG-2.4` | `A.7.2` `A.2.2` `A.6.2.6` `9` | `Art. 10` `Art. 17` | `AML.T0024` `AML.T0025` `AML.T0036` |
| [DSGAI15 Over-Broad Context Windows & Prompt Over-Sharing](../data-security/dsgai/dsgai15.md) | `MP-2.3` `MS-2.5` `MS-2.6` `MG-2.2` | `A.7.2` `A.6.2.3` `A.5.2` `8` | `Art. 10` `Art. 15` `Art. 17` | `AML.T0049` `AML.T0025` `AML.T0024` |
| [DSGAI16 Endpoint & Browser Assistant Overreach](../data-security/dsgai/dsgai16.md) | `GV-1.7` `MP-3.5` `MS-2.5` `MG-2.2` | `A.9.1` `A.6.1.2` `A.2.2` `4` | `Art. 9` `Art. 14` `Art. 29` | `AML.T0013` `AML.T0036` `AML.T0024` |
| [DSGAI17 Data Availability & Resilience Failures in AI Pipelines](../data-security/dsgai/dsgai17.md) | `MP-4.1` `MS-2.5` `MG-2.2` `MG-3.2` | `A.6.2.8` `A.6.2.6` `8` `10` | `Art. 15` `Art. 17` | `AML.T0029` `AML.T0034` `AML.T0036` |
| [DSGAI18 Inference & Data Reconstruction](../data-security/dsgai/dsgai18.md) | `GV-1.6` `MP-2.3` `MS-2.5` `MG-2.4` | `A.7.2` `A.5.2` `A.6.2.6` `6.1` | `Art. 10` `Art. 15` | `AML.T0024.000` `AML.T0025` `AML.T0024.001` |
| [DSGAI19 Human-in-the-Loop & Labeler Overexposure](../data-security/dsgai/dsgai19.md) | `GV-1.6` `MP-5.1` `MS-2.6` `MG-3.2` | `A.7.2` `A.10.1` `A.3.3` `7` | `Art. 10` `Art. 25` | `AML.T0024` `AML.T0036` `AML.T0020` |
| [DSGAI20 Model Exfiltration & IP Replication](../data-security/dsgai/dsgai20.md) | `MP-2.3` `MS-2.5` `MS-2.6` `MG-2.2` | `A.7.3` `A.6.1.2` `A.6.2.6` `6.1` | `Art. 15` `Art. 53(1)(a)` `Art. 17` | `AML.T0024.002` `AML.T0025` `AML.T0034` |
| [DSGAI21 Disinformation & Integrity Attacks via Data Poisoning](../data-security/dsgai/dsgai21.md) | `GV-1.7` `MS-2.5` `MS-3.3` `MG-2.2` | `A.7.2` `A.7.3` `A.5.2` `A.8.1` | `Art. 10` `Art. 15` `Art. 55(1)(a)` `Art. 50` | `AML.T0045` `AML.T0020` `AML.T0043` |

<small>Source: [OWASP GenAI Security Project Crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0 ([repository](https://github.com/GenAI-Security-Project/crosswalk)), CC BY-SA 4.0, retrieved 2026-12-18. The Agentic Skills Top 10 is so far mapped only to MAESTRO (draft rows), and the MCP Top 10 is not part of the crosswalk yet.</small>
