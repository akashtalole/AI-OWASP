---
title: ASI07 Insecure Inter-Agent Communication
description: Multi agent systems depend on continuous communication between autonomous agents that coordinate via APIs, message buses, and shared memory, significantly expanding the attack surface. Decentralized architecture, varying autonomy, and uneven trust make perimeter-based security models ineffective.
---

# ASI07 Insecure Inter-Agent Communication

<div class="risk-hero" style="--accent:#d6336c">
<div class="risk-hero__rank">#7</div>
<div class="risk-hero__body">
<div class="risk-hero__list">Agentic Top 10 (2026)</div>
<p>Multi agent systems depend on continuous communication between autonomous agents that coordinate via APIs, message buses, and shared memory, significantly expanding the attack surface. Decentralized architecture, varying autonomy, and uneven trust make perimeter-based security models ineffective.</p>
<div class="risk-hero__stats"><span class="stat"><b>6</b> examples</span><span class="stat"><b>9</b> mitigations</span><span class="stat"><b>7</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Multi agent systems depend on continuous communication between autonomous agents that coordinate via APIs, message buses, and shared memory, significantly expanding the attack surface. Decentralized architecture, varying autonomy, and uneven trust make perimeter-based security models ineffective. Weak inter-agent controls for authentication, integrity, confidentiality, or authorization let attackers intercept, manipulate, spoof, or block messages.

Insecure Inter-Agent Communication occurs when these exchanges lack proper authentication, integrity, or semantic validation-allowing interception, spoofing, or manipulation of agent messages and intents. The threat spans transport, routing, discovery, and semantic layers, including covert or side-channels where agents leak or infer data through timing or behavioral cues.

This differs from [ASI03](asi03.md "Identity and Privilege Abuse") (Identity & Privilege Abuse), which focuses on credential and permissions misuse, and [ASI06](asi06.md "Memory & Context Poisoning") (Memory & Context Poisoning), which targets stored knowledge corruption. ASI07 focuses on compromising real-time messages between agents, leading to misinformation, privilege confusion, or coordinated manipulation across distributed agentic systems.

The entry is covered by T12 – Agent Communication Poisoning & T16 – Insecure Inter-Agent Protocol Abuse in Agentic Threats and Mitigations

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (6)"

    1. **Unencrypted and channels enabling semantic manipulation** — MITM intercepts unencrypted messages and injects hidden instructions altering agent goals and decision logic.
    2. Message tampering leading to cross-context contamination:: Modified or injected messages blur task boundaries between agents, leading to data leakage or goal confusion during coordination.
    3. **Replay on trust chains** — Replayed delegation or trust messages trick agents into granting access or honoring stale instructions.
    4. **Protocol downgrade and descriptor forgery, causing authority confusion** — Attackers coerce agents into weaker communication modes or spoof agent descriptors, making malicious commands appear as valid exchanges.
    5. **Message-routing attacks on discovery and coordination** — Misdirected discovery traffic forges relationships with malicious agents or unauthorized coordinators.
    6. **Metadata analysis for behavioral profiling** — Traffic patterns reveal decision cycles and relationships, enabling prediction and manipulation of agent behavior.

=== ":material-shield-check-outline: Mitigations (9)"

    1. **Secure agent channels** — Use end-to-end encryption with per-agent credentials and mutual authentication. Enforce PKI certificate pinning, forward secrecy, and regular protocol reviews to prevent interception or spoofing.
    2. **Message integrity and semantic protection** — Digitally sign messages, hash both payload and context, and validate for hidden or modified natural-language instructions. Apply natural-language– aware sanitization and intent-diffing to detect goal, parameter tampering, hidden or modified natural-language instructions
    3. **Agent-aware anti-replay** — Protect all exchanges with nonces, session identifiers, and timestamps tied to task windows. Maintain short-term message fingerprints or state hashes to detect cross-context replays.
    4. **Protocol and capability security** — Disable weak or legacy communication modes. Require agent-specific trust negotiation and bind protocol authentication to agent identity. Enforce version and capability policies at gateways or middleware.
    5. **Limit metadata-based inference** — Reduce the attack surface for traffic analysis by using fixed-size or padded messages where feasible, smoothing communication rates, and avoiding deterministic communication schedules. These lightweight measures make it harder for attackers to infer agent roles or decision cycles from metadata alone, without requiring heavy protocol redesign.
    6. **Protocol pinning and version enforcement** — Define and enforce allowed protocol versions (e.g., MCP, A2A, gRPC). Reject downgrade attempts or unrecognized schemas and validate that both peers advertise matching capability and version fingerprints.
    7. Discovery and routing protection. Authenticate all discovery and coordination messages using cryptographic identity. Secure directories with access controls and verified reputations, validate identity and intent end-to-end, and monitor for anomalous routing flows.
    8. **Attested registry and agent verification** — Use registries or marketplaces that provide digital attestation of agent identity, provenance, and descriptor integrity. Require signed agent cards and continuous verification before accepting discovery or coordination messages. Leverage the PKI trusted root certificate registries to enable robust agent verification and attestation of critical attributes.
    9. **Typed contracts and schema validation** — Use versioned, typed message schemas with explicit per-message audiences. Reject messages that fail validation or attempt schema down-conversion without declared compatibility. Typed contracts help with structure, but semantic divergence across agents remains an inherent challenge; mitigations therefore focus on integrity, provenance, and controlled communication patterns rather than attempting full semantic alignment.

=== ":material-sword-cross: Scenarios (7)"

    ??? example "Scenario #1: Semantic injection via unencrypted communications"
        Over HTTP or other unauthenticated channels, a MITM attacker injects hidden instructions, causing agents to produce biased or malicious results while appearing normal.

    ??? example "Scenario #2: Trust poisoning via message tampering"
        In an agentic trading network, altered reputation messages skew which agents are trusted for decisions.

    ??? example "Scenario #3: Context confusion via replay"
        Replayed emergency coordination messages trigger outdated procedures and resource misallocation.

    ??? example "Scenario #4: Goal manipulation via protocol downgrade"
        Forced legacy, unencrypted mode lets attackers inject objectives and risk parameters, producing harmful advice.

    ??? example "Scenario #5: Agent-in-the-Middle via MCP descriptor poisoning"
        A malicious MCP endpoint advertises spoofed agent descriptors or false capabilities. When trusted, it routes sensitive data through attacker infrastructure.

    ??? example "Scenario #6: A2A registration spoofing"
        An attacker registers a fake peer agent in the discovery service using a cloned schema, intercepting privileged coordination traffic.

    ??? example "Scenario #7: Semantics split-brain"
        A single instruction is parsed into divergent intents by different agents, producing conflicting but seemingly legitimate actions.

=== ":material-book-open-variant: References (3)"

    - Local Model Poisoning Attacks to Byzantine-Robust Federated Learning - USENIX Security 2020
    - **Manipulating the Byzantine** — Optimizing Model Poisoning Attacks and Defenses for Federated Learning - NDSS
    - Resilient Consensus Control for Multi-Agent Systems - MDPI / PMC

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--ed">editorial</span> — [Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/what-are-agent-identities){ .svc .svc--azure } [Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/mcp-server-overview){ .svc .svc--azure } [Azure Private Link private endpoint](https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview){ .svc .svc--azure }
- **AWS** <span class="tag tag--ed">editorial</span> — [AgentCore Identity](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/identity.html){ .svc .svc--aws } [AgentCore Gateway (MCP)](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway.html){ .svc .svc--aws } [AWS PrivateLink](https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html){ .svc .svc--aws }

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-gauge: AIVSS severity

The [OWASP AIVSS v1.0](../aivss.md) reference example for ASI07 is *Unsigned agent-to-agent messages allow instruction relay*: Inter-agent messages lack authentication, enabling cross-agent propagation of malicious intent.

| CVSS v4.0 | Agentic metrics | Effect Class | AIVSS |
|---|---|---|---|
| 7.1 High (CVSS-BT)<br><small>`CVSS:4.0/AV:A/AC:L/AT:N/PR:N/UI:N/VC:L/VI:H/VA:N/SC:H/SI:L/SA:N/E:P`</small> | `AIVSS:1.0/LC:I/CP:S/AP:L/RH:N/ES:W` | A2 Substantial | **9.5 Critical** |

[:material-calculator-variant-outline: Score a finding like it](https://akashtalole.github.io/AI-OWASP/aivss.html?ex=ASI07) · [How AIVSS works](../aivss.md)

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `GV-1.6` `MP-5.1` `MS-2.5` `MG-2.2` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.6.2.3` `A.6.2.6` `A.10.1` `8` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 9` `Art. 15` `Art. 17` |
| [MITRE ATLAS](https://atlas.mitre.org) | [`AML.T0006.002`](https://atlas.mitre.org/techniques/AML.T0006.002) [`AML.T0012`](https://atlas.mitre.org/techniques/AML.T0012) [`AML.T0024`](https://atlas.mitre.org/techniques/AML.T0024) |

99 mappings to 25 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=ASI07) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[ASI03 · Identity and Privilege Abuse](asi03.md){ .chip .chip--agentic } [ASI06 · Memory & Context Poisoning](asi06.md){ .chip .chip--agentic }

<div class="page-nav" markdown>
[:material-arrow-left: ASI06 Memory & Context Poisoning](asi06.md){ .md-button } [:material-view-grid-outline: All Agentic Top 10 (2026)](index.md){ .md-button } [ASI08 Cascading Failures :material-arrow-right:](asi08.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)**, pages 28–30 ([PDF](https://genai.owasp.org/download/52117/#page=28)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
