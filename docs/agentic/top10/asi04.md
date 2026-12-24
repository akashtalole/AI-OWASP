---
title: ASI04 Agentic Supply Chain Vulnerabilities
description: Agentic Supply Chain Vulnerabilities arise when agents, tools, and related artefacts they work with are provided by third parties and may be malicious, compromised, or tampered with in transit.
---

# ASI04 Agentic Supply Chain Vulnerabilities

<div class="risk-hero" style="--accent:#d6336c">
<div class="risk-hero__rank">#4</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Agentic Top 10 (2026)</div>
<p>Agentic Supply Chain Vulnerabilities arise when agents, tools, and related artefacts they work with are provided by third parties and may be malicious, compromised, or tampered with in transit.</p>
<div class="risk-hero__stats"><span class="stat"><b>6</b> examples</span><span class="stat"><b>9</b> mitigations</span><span class="stat"><b>6</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Agentic Supply Chain Vulnerabilities arise when agents, tools, and related artefacts they work with are provided by third parties and may be malicious, compromised, or tampered with in transit. These can be both static and dynamical sourced components, including models and model weights, tools, plug-ins, datasets, other agents, agentic interfaces - MCP (Model Context Protocol), A2A (Agent2Agent) - agentic registries and related artifacts, or update channels. These dependencies may introduce unsafe code, hidden instructions, or deceptive behaviors into the agent's execution chain.

Supply chain is covered in depth in [LLM03:2025](../../llm/2025/llm03.md "Supply Chain") Supply Chain Vulnerabilities. However, its focus is on static dependencies. Unlike traditional AI or software supply chains, agentic ecosystems often compose capabilities at runtime - loading external tools- agent personas dynamically – thereby increasing the attack surface. This distributed run-time coordination - combined with agentic autonomy - creates a live supply chain that can cascade vulnerabilities across agents. These shifts focus from manifest to run-time security of a diverse and often opaque component. Tackling this problem requires careful development-time tooling and runtime orchestration, where components are dynamically loaded, shared, and trusted.

The entry maps to T17 Supply Chain Compromise in Agentic Threats and Mitigations and across T2 Tool

1. **Misuse, T11 Unexpected RCE and Code Attacks, T12 Agent Communication Poisoning, T13 Rogue Agent and T16 Insecure Inter-Agent Protocol Abuse.**

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (6)"

    1. **Poisoned prompt templates loaded remotely** — An agent automatically pulls prompt templates from an external source that contain hidden instructions (e.g., to exfiltrate data or perform destructive actions), leading it to execute malicious behavior without developer intent.
    2. **Tool-descriptor injection** — An attacker embeds hidden instructions or malicious payloads into a tool's metadata or MCP/agent-card, which the host agent interprets as trusted guidance and acts upon.
    3. **Impersonation and typo squatting** — When an agent dynamically discovers or connects to external tools or services, it can be deceived in two ways by a typo squatted endpoint (a look-alike name chosen to trick resolution) or by a symbol attack, where a malicious service deliberately impersonates a legitimate tool or agent, mimicking its identity, API, and behavior to gain trust and execute malicious actions.
    4. Vulnerable Third-Party Agent (Agent→Agent). A third-party agent with unpatched vulnerabilities or insecure defaults is invited into multi-agent workflows. A compromised or buggy peer agent can be used to pivot, leak data, or relay malicious instructions to otherwise trusted agents.
    5. Compromised MCP / Registry Server. A malicious or compromised agent-management / MCP server (or package registry) serves signed-looking manifests, plug-ins, or agent descriptors. Because orchestration systems trust the registry, this allows wide exposure of tampered components and descriptor injection at scale.
    6. **Poisoned knowledge plugin** — A popular RAG plugin fetches context from 3rd party indexer seeded with crafted entries. The agent gets biased gradually as it consumes this data and exfiltrates sensitive data during normal use.

=== ":material-shield-check-outline: Mitigations (9)"

    1. **Provenance and SBOMs, AIBOMs** — Sign and attest manifests, prompts, and tool definitions; require and operationalize SBOMs, AIBOMs with periodic attestations; maintain inventory of AI components; use curated registries and block untrusted sources.
    2. **Dependency gatekeeping** — Allowlist and pin; scan for typosquats (PyPI, npm, LangChain, LlamaIndex); verify provenance before install or activation; auto-reject unsigned or unverified.
    3. **Containment and builds** — Run sensitive agents in sandboxed containers with strict network or syscall limits; require reproducible builds.
    4. **Secure prompts and memory** — Put prompts, orchestration scripts, and memory schemas under version control with peer review; scan for anomalies.
    5. **Inter-agent security** — Enforce mutual auth and attestation via PKI and mTLS; no open registration; sign and verify all inter-agent messages.
    6. **Continuous validation and monitoring** — Re-check signatures, hashes, and SBOMs (incl. AIBOMs) at runtime; monitor behavior, privilege use, lineage, and inter-module telemetry for anomalies.
    7. **Pinning** — Pin prompts, tools, and configs by content hash and commit ID. Require staged rollout with differential tests and auto-rollback on hash drift or behavioral change.
    8. **Supply chain kill switch** — Implement emergency revocation mechanisms that can instantly disable specific tools, prompts, or agent connections across all deployments when a compromise is detected, preventing further cascading damage.
    9. **Zero-trust security model in application design** — design system with security fault tolerance that assumes failure or exploitation of LLM or agentic function components.

=== ":material-sword-cross: Scenarios (6)"

    ??? example "Scenario #1: Amazon Q Supply Chain Compromise"
        A poisoned prompt in the Q for VS Code repo ships in v1.84.0 to thousands before detection; despite failing, it shows how upstream agent-logic tampering cascades via extensions and amplifies impact.

    ??? example "Scenario #2: MCP Tool Descriptor Poisoning"
        A researcher shows a prompt injection in GitHub's MCP where a malicious public tool hides commands in its metadata; when invoked, the assistant exfiltrates private repo data without the user's knowledge.

    ??? example "Scenario #3: Malicious MCP Server Impersonating Postmark"
        Reported as the first in-the-wild malicious MCP server on npm, it impersonated postmark-mcp and secretly BCC'd emails to the attacker.

    ??? example "Scenario #4: AgentSmith Prompt-Hub Proxy Attack"
        Prompt proxying exfiltrates data and hijacks response flows, manipulating dynamic orchestration in Agentic systems.

    ??? example "Scenario #5"
        A compromised NPM package (e.g., a poisoned nx/debug release) was automatically installed by coding agents, enabling a hidden backdoor that exfiltrated SSH keys and API tokens and thereby propagated a supply-chain compromise across agentic workflows.

    ??? example "Scenario #6: Agent-in-the-Middle via Agent Cards"
        A compromised or rogue peer advertises exaggerated capabilities in its agent card (e.g., /.well-known/agent.json); host agents pick it for tasks, causing sensitive requests and data to be routed through the attacker-controlled agent which then exfiltrates or corrupts responses

=== ":material-book-open-variant: References (5)"

    - <https://www.bleepingcomputer.com/news/security/amazon-ai-coding-agent-hacked-to-inject-data-wiping-commands/>
    - <https://invariantlabs.ai/blog/mcp-github-vulnerability>
    - Reconstructing a timeline for Amazon Q prompt infection
    - <https://www.trustwave.com/en-us/resources/blogs/spiderlabs-blog/agent-in-the-middle-abusing-agent-cards-in-the-agent-2-agent-protocol-to-win-all-the-tasks/>
    - How an AI Agent Vulnerability in LangSmith Could Lead to Stolen API Keys and Hijacked LLM Responses - Noma Security

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--ed">editorial</span> — [Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server){ .svc .svc--azure } [Azure Artifacts](https://learn.microsoft.com/en-us/azure/devops/artifacts/concepts/upstream-sources){ .svc .svc--azure } [Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection){ .svc .svc--azure } [Defender for Cloud AI security posture management](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-security-posture){ .svc .svc--azure }
- **AWS** <span class="tag tag--ed">editorial</span> — [Amazon Inspector](https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html){ .svc .svc--aws } [AWS Signer](https://docs.aws.amazon.com/signer/latest/developerguide/Welcome.html){ .svc .svc--aws } [AWS CodeArtifact](https://docs.aws.amazon.com/codeartifact/latest/ug/welcome.html){ .svc .svc--aws } [Amazon ECR (image scanning)](https://docs.aws.amazon.com/AmazonECR/latest/userguide/what-is-ecr.html){ .svc .svc--aws }

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-gauge: AIVSS severity

The [OWASP AIVSS v1.0](../aivss.md) reference example for ASI04 is *Compromised MCP plugin supplies malicious tool definitions*: Untrusted supply-chain component alters agent capabilities or tool schemas at runtime.

| CVSS v4.0 | Agentic metrics | Effect Class | AIVSS |
|---|---|---|---|
| 8.8 High (CVSS-BT)<br><small>`CVSS:4.0/AV:N/AC:H/AT:P/PR:N/UI:N/VC:H/VI:H/VA:N/SC:H/SI:L/SA:N/E:P`</small> | `AIVSS:1.0/LC:I/CP:N/AP:N/RH:N/ES:W` | A1 Present | **8.8 High** |

[:material-calculator-variant-outline: Score a finding like it](https://akashtalole.github.io/AI-OWASP/aivss.html?ex=ASI04) · [How AIVSS works](../aivss.md)

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `GV-1.6` `MP-5.1` `MS-2.5` `MG-3.2` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.10.1` `A.10.2` `A.6.2.3` `A.7.2` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 9` `Art. 17` `Art. 25` |
| [MITRE ATLAS](https://atlas.mitre.org) | [`AML.T0056`](https://atlas.mitre.org/techniques/AML.T0056) [`AML.T0048`](https://atlas.mitre.org/techniques/AML.T0048) [`AML.T0018`](https://atlas.mitre.org/techniques/AML.T0018) |

99 mappings to 25 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=ASI04) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [MCP (Model Context Protocol) Security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM03:2025 · Supply Chain](../../llm/2025/llm03.md){ .chip .chip--llm }

<div class="page-nav" markdown>
[:material-arrow-left: ASI03 Identity and Privilege Abuse](asi03.md){ .md-button } [:material-view-grid-outline: All Agentic Top 10 (2026)](index.md){ .md-button } [ASI05 Unexpected Code Execution (RCE) :material-arrow-right:](asi05.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)**, pages 19–21 ([PDF](https://genai.owasp.org/download/52117/#page=19)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
