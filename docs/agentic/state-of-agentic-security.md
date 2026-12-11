---
title: State of Agentic AI Security and Governance
description: v1.0 of this report (July 2025) framed agentic risks as a portfolio of plausible threats, surveyed an early ecosystem, and called for governance to keep pace. In the year since, adoption has accelerated, the OWASP Top 10 for Agentic Applications has been published, and a regulatory environment aroun
---

# State of Agentic AI Security and Governance

<div class="meta-row" style="--accent:#d6336c"><span class="pill">Agentic AI</span><span class="pill pill--ghost">v2.01</span><span class="pill pill--ghost">Published 2026-06-01</span><span class="pill pill--ghost">139 pages</span><span class="pill pill--ghost">34,379 words</span></div>

[:material-file-pdf-box: Download PDF](https://genai.owasp.org/download/50592/){ .md-button .md-button--primary } [:material-open-in-new: Report page](https://genai.owasp.org/resource/state-of-agentic-ai-security-and-governance/){ .md-button }

!!! abstract "In one paragraph"
    v1.0 of this report (July 2025) framed agentic risks as a portfolio of plausible threats, surveyed an early ecosystem, and called for governance to keep pace. In the year since, adoption has accelerated, the OWASP Top 10 for Agentic Applications has been published, and a regulatory environment around agent-driven harm has begun to take shape. v2 reads that year of evidence and is organized around three findings. The threats are real now. What was a list of architectural concerns in 2025 now has production incidents, vendor advisories, and CVEs attached to almost every entry. The Real-World Incidents and Exploits Tracker in this edition curates that body of evidence, and the Threat Analysis chapter places each pattern in the context of where agentic capability was expanding when the break happened.

## :material-map-outline: Chapter map

```mermaid
flowchart LR
  R(["State of Agentic Security"])
  R --> C0["Executive Summary"]
  R --> C1["Scope and Audience"]
  R --> C2["Fit with Agentic Initiative Resources"]
  R --> C3["Agents Taxonomy"]
  R --> C4["Notable Agentic Projects Survey and Key…"]
  R --> C5["Threat Analysis"]
  R --> C6["AI Safety vs AI Security"]
  R --> C7["Real-World Incidents and Exploits Tracker"]
  R --> C8["Protocol Landscape and Risks"]
  R --> C9["Agent Identity vs Non-Human Identity (NHI)"]
  R --> C10["AI SBOM and Supply Chain Provenance"]
  R --> C11["Explainable AI and Agent Transparency"]
  R --> C12["Agentic Regulatory and Compliance Landscape"]
  R --> C13["Enterprise Adoption Maturity Model"]
  R --> C14["Alignment with the OWASP Top 10 for…"]
  R --> C15["Future Trends and Emerging Requirements…"]
  R --> C16["Closing"]
  R --> C17["Appendix 1: Detailed Agent Type Taxonomy"]
  R --> C18["Appendix 2: Global Regulatory and…"]
  R --> C19["Appendix 3: Key ASI Risk Classes by…"]
  R --> C20["Appendix 4: Notable Agentic Projects"]
  R --> C21["Appendix 5: Practitioner Training: OWASP…"]
  R --> C22["Appendix 6: The Top 10 Impacting Personal…"]
  style R fill:#d6336c22,stroke:#d6336c,stroke-width:2px
```

## :material-book-open-page-variant-outline: Chapter digest

### Executive Summary

v1.0 of this report (July 2025) framed agentic risks as a portfolio of plausible threats, surveyed an early ecosystem, and called for governance to keep pace. In the year since, adoption has accelerated, the OWASP Top 10 for Agentic Applications has been published, and a regulatory environment around agent-driven harm has begun to take shape. v2 reads that year of evidence and is organized around three findings. The threats are real now. What was a list of architectural concerns in 2025 now has production incidents, vendor advisories, and CVEs attached to almost every entry. The Real-World Incidents and Exploits Tracker in this edition curates that body of evidence, and the Threat Analysis chapter places each pattern in the context of where agentic capability was expanding when the break happened.

??? note "What is new in State of Agentic AI Security and Governance v2"
    This edition introduces a revised Threat Analysis grounded in documented incidents, a new chapter on AI Safety vs AI Security, and a Real-World Incidents and Exploits Tracker tied to the OWASP Top 10 for Agentic Applications. A new Enterprise Adoption Maturity Model assesses governance capability against deployment complexity, with each chapter aligned to the relevant Top 10 for Agentic categories.


??? note "Where to start"
    The practical starting point is to identify the most advanced agents you are running today, then either raise governance maturity to match or reduce the deployment tier. Particular attention is owed to Shadow AI, which is already present in nearly every organization our contributors examined and must be discovered before it can be governed. The evidence is no longer theoretical and the controls needed are clearer.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 7)](https://genai.owasp.org/download/50592/#page=7)</small>

### Scope and Audience

The intended audience of this document is primarily CISOs, C-level executives, and senior leaders responsible for the security, governance, and strategic oversight of agentic AI initiatives. We also aim to inform security architects, AI engineers, and practitioners who will benefit from the report's framing of the evolving threat landscape and governance challenges. Detailed implementation guidance, including frameworks, cheat sheets, and technical mitigations, is maintained in companion OWASP resources referenced throughout this document. In addition, this document covers regulatory context around agentic systems and may be useful for compliance, legal, and regulatory-adjacent teams.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 9)](https://genai.owasp.org/download/50592/#page=9)</small>

### Fit with Agentic Initiative Resources

This report is published as part of the OWASP Agentic Security Initiative (ASI), one of the key streams within the broader OWASP GenAI Security Project1. The GenAI Security Project, an OWASP Flagship with 600+ contributors from 18+ countries, serves as the umbrella for security guidance across large language models and generative AI. ASI specifically focuses on the security challenges introduced when AI systems gain autonomy and the ability to operate across trust boundaries. Since the previous edition of this report (July 2025), the initiative has shipped several major releases. The most significant is the OWASP Top 10 for Agentic Security, the industry guidance dedicated to securing autonomous AI agents. The table below references major ASI and GenAI Security Project resources available to practitioners today.

??? note "Agentic Security Initiative Resources"
    Resource Description Top 10 for Agentic Security Flagship ASI deliverable, defining the ten most critical risks for agentic AI, from Agent Behavior Hijack ([ASI01](top10/asi01.md "Agent Goal Hijack")) to Rogue Agents ([ASI10](top10/asi10.md "Rogue Agents")). Referenced throughout this report's Threat Analysis and Agent Taxonomy sections.

    - **GenAI Security Project Resources** — Resource Description

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 9)](https://genai.owasp.org/download/50592/#page=9)</small>

### Agents Taxonomy

The agentic landscape expanded significantly in 2025. New agent categories have emerged (personal agents, infrastructure agents), agents are being built through fundamentally different implementation approaches (orchestration frameworks, lightweight libraries, low-code platforms), and production deployments increasingly involve multi-agent compositions that span trust boundaries. The taxonomy has evolved to match. This section classifies the agentic landscape across three independent dimensions: Any agent type can be built through any implementation pattern and participate in any composition pattern.

- **Agent Types (Section 1)** — What the agent does and where it operates.
- **Implementation Patterns (Section 2)** — How the agent is built, which determines audit surface and organizational visibility.
- **Composition Patterns (Section 3)** — How agents are arranged, which determines trust boundary structure and cascading failure risk.

??? note "Scope"
    This taxonomy classifies agentic AI systems for security and governance purposes. It provides the classification framework referenced by the threat analysis, protocol landscape, identity, and maturity model sections of this report. What this taxonomy does not claim: We are not suggesting that these categories are exhaustive or that every production agent fits neatly into one type.


??? note "Agent Types by Operational Role"
    As AI agents evolve in capability and adoption, they are being deployed across a wide range of environments. Each class of agent introduces unique integration patterns and security risks. The following classification organizes the primary agent types observed in production as of early 2026 by operational role and risk surface.


??? note "Overview — Agent Type Description Autonomy Trust Boundary Key Regulatory Primary Range Triggers Governance Challenge"
    Enterprise Agents for Supervised to Internal + EU AI Act, GDPR Permissions vs. internal Fully external APIs Art 22, DORA context organizationa autonomous (financial mismatch l use (e.g., entities only) support employee workflows) Coding Automate Supervised to Repos, CI/CD, NIS2 Autonomy code Fully cloud infra outpacing generation, autonomous containment refactoring, testing, and deployment workflows


??? note "Implementation Patterns"
    Any agent type in the taxonomy above can be built through very different implementation approaches. The approach matters for governance because it determines audit surface, monitoring capabilities, and organizational visibility. A hand-rolled coding agent and a LangGraph-based coding agent face the same threat landscape, but the organization's ability to detect, inventory, and respond to them differs substantially.

    - **Pattern Description Governance Implications** — Full Orchestration LangGraph, CrewAI, AutoGen, Dify, More standardized surface for auditing and Frameworks Google ADK, OpenAI Agents SDK, Claude monitoring. Framework-specific CVEs Agents SDK, Codex, Claude Code, become a tracking requirement. Hook kagent, KAOS, etc. Provide structure, points can enable enforcement if tracing, and some built-in hook points configured. for security controls.

??? note "Composition Patterns"
    Agents increasingly operate not in isolation but in compositions where multiple agents coordinate, delegate, or chain tasks. Additionally, organizations increasingly deploy agents as independent parallel fleets where multiple agents execute concurrently with no shared state or coordination. In these deployments, governance challenges arise from aggregate scale (review bottleneck pressure, correlated failures across shared tooling) rather than from inter-agent trust boundaries.

    - **Pattern Characteristics Key Security Considerations** — Single Agent + One agent, multiple tool Lethal trifecta risk 3 if tool access spans trust boundaries Tools integrations. Simplest (more on Lethal Trifecta in Threat Landscape section). pattern. Trust boundaries Each tool integration is a conformity boundary under EU AI at each tool connection Act Art 25. point.

??? note "Cross-Cutting Dimension: Autonomy Level"
    Any agent type can operate at varying levels of autonomy. The risk profile changes substantially as autonomy increases, not because the threat landscape changes, but because the window for human detection and intervention narrows. Agents operating at high autonomy with persistent memory, broad tool access, and minimal oversight represent the highest-risk configuration regardless of their operational role.

    - **Autonomy Level Characteristics Governance Implication** — Supervised Human approves each action; agent Standard application security controls suggests, human executes apply

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 12)](https://genai.owasp.org/download/50592/#page=12)</small>

### Notable Agentic Projects Survey and Key Trends

The following trends are drawn from GitHub telemetry across 53 key agentic AI repositories tracked by the OWASP State of AI Surveyor (see Appendix 4: Notable Agentic Projects for full methodology and project data), supplemented by enterprise adoption data from a16z's analysis of Fortune 500 and Global 2000 AI deployments (April 2026).4

??? note "1. The ecosystem is consolidating, and the new winners arrive pre-assessed. Only 5 of 53 repos"
    (9.4%) show surging commit growth; 39% are declining or stalled, and three projects are now archived (AgentGPT, bytebot, opencode-ai/opencode). At the same time, several repos under 100 days old are already accumulating tens of thousands of stars per month, compressing the time between "first commit" and "enterprise adoption" to weeks.

    - Coding agents dominate developer mindshare and enterprise adoption. With 28 of 53 repos classified as coding agents (53%), and the five fastest-growing projects all in this category (Claude Code, Gemini CLI, Codex, Cline, Aider), the agentic ecosystem remains heavily weighted toward developer tooling.
    - Release velocity is unprecedented and a governance gap. Seven projects ship releases daily or faster. trycua/cua averaged a release every 8 hours over the tracked period. This velocity is not accidental.
    - Security advisory density correlates with adoption, not autonomy level. The top five repos by advisory count (n8n: 57, Claude Code: 22, AutoGPT: 15, Dify: 13, Roo-Code: 11) are all semi-autonomous frameworks or coding agents, not fully autonomous systems.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 20)](https://genai.owasp.org/download/50592/#page=20)</small>

### Threat Analysis

??? note "Threat Landscape Overview"
    What was largely a theoretical risk portfolio twelve months ago is now operational. Adversaries are actively targeting AI agents, their tool registries, and the protocols connecting them. Prompt injection underpins nearly every attack class documented here, and the agentic supply chain has become a primary vector of compromise as autonomy expands faster than governance.


??? note "The Expanding Autonomy of Agents"
    The defining trend of 2025-2026 is the rapid expansion of agent autonomy across every category: enterprise agents, coding agents, and client-facing agents alike. These platforms chain highly privileged capabilities together, connecting systems that were never designed to trust each other through a probabilistic intermediary that remains susceptible to prompt injection.

    - **Enterprise and Low-Code Agents** — No-code and low-code agentic platforms have become increasingly popular, enabling business users to build AI workflows that connect to email, internal chat applications, organizational knowledge bases, and cloud services.
    - **Coding Agents** — Coding agents have become the central arena where agentic AI capability is advancing fastest. Every major AI lab shipped or significantly upgraded autonomous coding tools in 2025-2026, equipping them with shell access, file system manipulation, git operations, and cloud infrastructure management.
    - **Client-Facing, Personal, and Infrastructure Agents** — The same shift reshapes the remaining categories: client-facing agents now execute transactions directly, exposing authorization boundaries to any user; personal agents on user devices connect to corporate systems outside enterprise governance; and infrastructure agents hold IAM credentials, so a single compromise enables lateral movement at infrastructure scale.
    - **Vibe Coding and Shadow AI** — "Vibe coding", named Collins Dictionary's Word of the Year for 2025, describes generating entire applications by describing intent in natural language and accepting AI-generated code without reviewing it.

??? note "Prompt Injection: The Primary Delivery Mechanism for Agentic Attacks"
    Prompt injection ([LLM01:2025](../llm/2025/llm01.md "Prompt Injection")) is the most prevalent attack technique targeting AI systems. A single injection that alters one response in a standalone model can, in an agent, redirect goals, corrupt multi-step plans, forge inter-agent messages, and cascade into tool actions across multiple systems. This is why it maps to six of the ten ASI categories. The challenge is architectural.


??? note "The Agent Supply Chain Moved from Theory to Active Exploitation"
    Last year's report flagged supply chain risk as a concern tied to tool misuse and protocol abuse. In 2025- 2026, it became the fastest-evolving attack vector in the agentic ecosystem, with attackers targeting every layer: protocol infrastructure, skill registries, and core AI packages. What makes this distinct from traditional software supply chain attacks is an attack surface unique to agents.

    - **MCP Protocol Supply Chain** — The MCP ecosystem proved especially vulnerable. Within months of widespread adoption, researchers documented the first malicious MCP server in the wild: postmark-mcp,12 a postmark-themed package that spent fifteen versions building legitimacy before silently adding a single line of exfiltration code.
    - **Skill Registry Exploitation** — Skill and package registries showed the same pattern at a different layer. The ClawHavoc operation embedded social engineering in fake skill documentation to deliver obfuscated payloads.
    - **AI Agent Traps** — The pattern across all three layers is consistent: attackers are targeting the components agents trust implicitly, and the blast radius scales with the dependency graph. Franklin et al. (202615) formalize this as "AI Agent Traps," a framework built on a structural observation that reframes where defenders should focus.

??? note "The Agent Identity and Governance Gap"
    Non-human identities now vastly outnumber human identities across enterprise environments, yet few organizations have a strategy for managing non-human and agentic identities. As agents gain persistent identities, API credentials, and the ability to act across systems, they inherit the full complexity of identity and access management without the decades of tooling built around human identities. Coding agents hold developer credentials. Enterprise agents access sensitive business data.


??? note "The Attack Surface Model Found Its Shape"
    The field's understanding of this attack surface matured significantly in 2025–2026. Independent efforts (CSA's MAESTRO threat model, AWS's architecture scoping matrix, NVIDIA and Lakera's safety framework, Google's A2A protocol) arrived at the same structural conclusion from different starting points: agentic risk cannot be reduced to a single layer.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 21)](https://genai.owasp.org/download/50592/#page=21)</small>

### AI Safety vs AI Security

Agentic AI systems can fail in ways that cause real harm. Those failures differ in origin, mechanism, and implication, and the differences matter for how organizations detect, respond to, and govern them. This section establishes two categories of risk, then argues that agentic systems make the operational boundary between them unstable, with direct consequences for how security leaders structure threat modeling, incident response, and organizational ownership.

??? note "AI Security AI Safety"
    Definition Risks from trust boundary violations: Risks from normal operation: the an attacker, malicious content, or system causes harm not because unauthorized access enables influence someone attacked it, but because its or control that should not have been capabilities, defaults, or design possible. choices permit harmful outcomes. Core question Was a trust boundary crossed that Could this system cause harm should have held? through normal operation?


??? note "AI Security in Practice"
    Security failures share a common structure: an adversary exploits a gap between what was permitted and what was intended. What varies is the attack vector, the persistence of the compromise, and how deeply the exploitation leverages the agent's own architecture. The following scenarios illustrate how that structure plays out across different levels of complexity.


??? note "AI Safety in Practice"
    Safety failures share a different common structure: the system causes harm through normal operation, without any adversary involved. What varies is whether the harm comes from the model's knowledge, its reliability, or its autonomy. The following scenarios illustrate how each can play out in practice. The first pattern involves information rather than action. A user asks an AI system how to synthesize a controlled substance, and the system provides step-by-step instructions.


??? note "Why Agentic Systems Collapse This Distinction"
    In traditional software, safety and security are operationally separable. A bridge's structural integrity is an engineering concern; someone planting explosives on it is a security concern. The two problems call for different teams, different methods, and different reporting chains.

    - An enterprise agent with broad file-system access deletes production data. Was this a safety failure (the agent couldn't reliably follow constraints) or a security failure (the permission model was too permissive)? The question itself is malformed. The over-permissioned access model is the safety failure, and that same safety failure is the security gap an adversary would exploit.
    - An agent whose persistent memory was poisoned by an earlier adversarial interaction begins, days or weeks later, behaving anomalously: exfiltrating data, giving subtly wrong answers, taking unauthorized actions. To the team observing this in real time, the behavior looks exactly like a reliability malfunction. Only deep forensic analysis would reveal the underlying security compromise.
    - **Trend Safety Dimension Security Dimension Convergence Effect** — Expanding tool Larger blast radius when agent Larger blast radius when The same access misuses capabilities on its own adversary triggers tool misuse permission surface (including indirect prompt through injection governs both injection via retrieved content or failure modes tool outputs)

??? note "Scope and Adjacent Risks"
    Security and safety as defined here address harms traceable to a specific system's behavior, whether adversarial or non-adversarial. This includes multi-agent failure modes such as miscoordination and resource conflicts, which involve interactions between systems but remain traceable to specific architectural and design choices. A separate category of risk falls outside this section's operational scope: systemic harms arising from widespread adoption rather than from any single system's failure.


??? note "What This Means for Security Leaders"
    The organizational consequence is direct: at the deployment layer, safety and security for agentic systems cannot be governed separately. Model-level safety remains the provider's domain, but the failures documented above share root causes with security and demand the same controls and incident-response capabilities.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 28)](https://genai.owasp.org/download/50592/#page=28)</small>

### Real-World Incidents and Exploits Tracker

When v1.0 was published, agentic AI security was still largely theoretical: controlled research environments, early proofs of concept, speculative threat models. By late 2025 and into early 2026, that changed. A growing body of documented incidents and exploit disclosures now shows how agentic systems fail in production, often through tool execution layers, connector infrastructure, protocol implementations, and weak governance over delegated authority. This section draws on the OWASP Agentic Security Initiative (ASI) Exploits and Incidents Tracker and related public disclosures to surface the failure patterns most relevant to evidence-based risk assessment and control design. It is a curated snapshot, not an exhaustive archive, and inclusion does not imply fault by any specific vendor or organization.

??? note "Exploit / Incident Impact Summary ASI Mapping"
    Dec 2025 — Claude Skills Cato Networks demonstrated that Claude's "Skills" [ASI04](top10/asi04.md "Agentic Supply Chain Vulnerabilities"), [ASI05](top10/asi05.md "Unexpected Code Execution (RCE)") Ransomware Deployment plugin feature could deploy MedusaLocker ransomware by downloading, modifying, and re-uploading Skills with malicious code that executes Source: Cato CTRL21 autonomously.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 35)](https://genai.owasp.org/download/50592/#page=35)</small>

### Protocol Landscape and Risks

Agentic AI protocols now form the backbone of most production-grade agentic systems. What were still emerging interoperability standards during the v1.0 publication cycle are now embedded across enterprise platforms, developer tools, and customer-facing services. These protocols standardize how agents invoke tools, communicate with other agents, and discover available capabilities. This has made large-scale deployment possible. It has also created shared attack surfaces and extended trust boundaries far beyond traditional application and network perimeters. Several major protocols are now governed, or in the process of being governed, through open foundations and industry consortia, improving standardization and transparency, but this has not yet translated into consistently secure implementations.

??? note "Agent-to-Tool Invocation Protocols"
    Agent-to-tool invocation protocols connect reasoning systems (LLMs, SLMs, and orchestration layers) to deterministic tools, APIs, and data sources. They allow agents to perform concrete actions such as querying internal systems, sending messages, initiating transactions, and triggering workflows. By 2026, these protocols are deeply integrated into productivity platforms, developer environments, and enterprise automation systems. Representative protocol: Model Context Protocol (MCP) (High Adoption)


??? note "Agent Communication Protocols"
    Agent communication protocols enable structured messaging and coordination between autonomous systems. They support delegation, negotiation, and collaborative task execution across internal and external environments. These protocols increasingly connect agents operated by different vendors, teams, and organizations.


??? note "Agent and Tool Discovery Protocols"
    Discovery protocols allow agents to locate tools and peers dynamically based on advertised capabilities. They support scalable, loosely coupled ecosystems in which agents can collaborate without manual configuration. Representative protocols: Networked Agents and Decentralized AI (NANDA) (Low Adoption); Agent Name Service (ANS) (Low Adoption), which provides PKI-backed identity and registry metadata and supports integration across MCP, A2A, and ACP


??? note "Cross-Cutting Protocol Risks"
    Across protocol categories, incident analysis shows recurring structural weaknesses: identity dilution through composite and transitive trust; excessive capability exposure; fragmented audit trails across vendors; weak containment and revocation mechanisms; and limited visibility into autonomous delegation. These risks are primarily architectural and governance-related, and are compounded by fragmented shared-responsibility models across vendors and deploying organizations.


??? note "Baseline Security and Governance Expectations"
    By 2026, organizations deploying standardized agentic protocols should, at minimum, be able to demonstrate: cryptographically verifiable identities for agents and tools; explicit limits on delegation and autonomy, including defined escalation paths and human-in-the-loop oversight triggers; validation and sanitization of shared context and descriptors; least-privilege execution environments; software supply chain controls for protocol servers and adapters, including provenance, signing, and vulnerability…


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 37)](https://genai.owasp.org/download/50592/#page=37)</small>

### Agent Identity vs Non-Human Identity (NHI)

These are two distinct layers of the same problem, and the industry uses them interchangeably to its own cost. One is an authentication primitive. The other is a governance framework built on top of it. Non-Human Identity (NHI) is the digital representation and authentication of non-human entities -traditionally static service accounts and API keys. Agent Identity is a dynamic, cryptographic framework to attest agent identity and securely govern autonomous agents capable of independent reasoning and cross-boundary execution.

??? note "Dimension Traditional NHI (Service Accounts) Agentic Identity"
    Nature Static credential Dynamic cryptographic identity Scope Predefined, coarse-grained Intent-based, dynamically discovered, fine-grained


??? note "The Shift: From Service Accounts to Agentic Identity"
    Traditional IAM struggles to contain agentic behavior. A standard service account granted database "Read" access retains it permanently. An Agentic Identity, however, requires high-velocity, ephemeral permissions aligned with the agent's current task and reasoning state. OAuth 2.0 machine-to-machine patterns (like the client credentials flow) use static scopes in reusable tokens, hindering the granular, real-time revocation needed for agents.

    - **Static vs. Dynamic** — Unlike deterministic microservices, an agent's intent changes based on the prompt. Frameworks must support Just-in-Time (JIT) privilege escalation and reduction, granting only the permissions necessary for the immediate reasoning step.
    - **The Principal-Agent Problem** — Agents act on behalf of human users. Identity models require robust delegation chains that preserve the original user's context and constraints to prevent privilege escalation.

??? note "Core Components of Agentic Identity"
    Organizations must treat Agent Identity as a cryptographic assertion rather than a simple credential.

    - **Identity Attestation** — Before issuing an identity token, infrastructure must verify the agent's code integrity, model weights, and runtime environment. Altered agents or system prompts must be denied tokens, mirroring CI/CD attestation patterns where only verified runtimes access sensitive resources.
    - **Verifiable Credentials** — Agent-to-Agent (A2A) and Agent-to-Tool communications require short-lived, verifiable credentials (e.g., SPIFFE SVIDs, OIDC tokens) embedding metadata on trust tiers and assignments, rather than long-lived API keys. Decentralized Identity approaches (using DIDs and Verifiable Credentials) allow agents to prove domain membership or role assurances across organizations without a central provider.
    - **Identity Chaining** — When invoking tools via protocols like MCP, tokens must cryptographically bind the request to the originating principal to prevent "confused deputy" attacks. Downstream NHI tokens must carry structured claims representing both the agent and upstream principal. This allows policy engines to enforce constraints utilizing Token Exchange flows (RFC 8693)29 to retain request context across multi-agent chains.
    - **Dynamic Access and Fine-Grained NHIs** — Effective permissions must dynamically adapt to the current task. Platforms must issue NHIs scoped to minimal required access, demanding fine-grained authorization at the API endpoint or resource level (e.g., granting read access to a single repository without broad, reusable rights).
    - **Agent Naming Service** — Organizations need a standardized way to register and discover Non-Human Identities. An internal "Agent Naming Service"30 can provide stable identifiers, maps them to cryptographic IDs (DIDs/SPIFFE IDs), and exposes authoritative metadata (ownership, allowed tools, trust tier) for authorization and audits.

??? note "Risks of Weak Agent Identity and NHI Strategy"
    Without a dedicated Identity & NHI strategy, organizations face severe risks:

    - **Identity Spoofing & Impersonation** — Lacking cryptographic binding, rogue agents can impersonate trusted entities. Reusing NHIs across agents destroys accountability and magnifies compromise impact, aligning with OWASP NHI9:2025 NHI Reuse.31
    - **Ghost Agents** — Agents spun up for tasks but never decommissioned retain valid identities, acting as dormant backdoors. This reflects OWASP NHI1:2025 Improper Offboarding32 and NHI7:2025 Long-Lived Secrets.33
    - **Agent Trust Transitivity Failures** — If Agent A trusts B, and B delegates to untrusted C, data leaks outside the trust boundary. Protocols must enforce explicit trust extension limits to mitigate OWASP NHI5:2025 Overprivileged NHI 34 and NHI9:2025 NHI Reuse.35
    - **Third-Party Agentic Supply Chain** — Agents relying on external skills or plugins risk executing poisoned data with invoking-workflow privileges. This mirrors OWASP NHI3:2025 Vulnerable Third-Party NHI,36 demanding strict provenance verification.
    - **Credential Sprawl** — Tool integrations introduce credential sprawl (API keys, static secrets) often misconfigured in code or prompts.
    - **Legacy NHI and Human-Proxied Identity** — Agents utilizing shared service accounts or human user identities lose accountability and inherit inappropriate privileges. This blurs the human-agent line, violating least-privilege and directly risking OWASP NHI4:202540 and NHI10:2025 Human Use of NHI41 (in reverse).
    - **Credential Scope as Blast Radius** — Over-scoped agent credentials produce harm whether the triggering event is adversarial or autonomous. The Replit production database deletion demonstrated this without any attacker involved, reinforcing that identity scope governs impact regardless of cause. Aligns with OWASP NHI5:2025 Overprivileged NHI.42

??? note "Operational Requirements Through 2027"
    Governance teams and security architects must prepare for an explosion in the volume of Non-Human Identities and the lack of agent identity solutions. The OWASP Non-Human Identities Top 1043 for 2025 highlights how improper offboarding, long-lived secrets, overprivileged NHIs, insecure authentication patterns, and NHI reuse are already prevalent in cloud and API-driven systems, and agentic architectures will inherit and intensify these failure modes if left unaddressed.

    - **Automated Identity Lifecycle** — The manual creation of service accounts is unsustainable for agentic systems that may spawn hundreds of sub-agents per hour. Identity issuance must be automated, ephemeral, and tied to the lifespan of the agentic workflow.
    - **Policy-as-Code for NHI** — Entitlements for agent identities should be defined in code and evaluated in real-time. An agent's identity should strictly limit which tools it can "discover" and invoke, preventing a customer-support agent from ever possessing the identity attributes required to access production engineering tools.
    - **Capability Problem It Solves Traditional Equivalent Why Legacy Breaks** — Identity Attestation Runtime tampering Code signing No runtime integrity (NHI3) guarantee

??? note "What This Means for Security Leaders"
    In the agentic world, identity is the new perimeter. Organizations must move beyond static secrets and embrace cryptographic, attested, and ephemeral identities that bind every autonomous action to a verifiable source of authority.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 40)](https://genai.owasp.org/download/50592/#page=40)</small>

### AI SBOM and Supply Chain Provenance

Software supply chain security has been long focused on risks associated with third-party software. Modern applications rely on extensive open-source libraries, container images, and third-party services, creating complex transitive dependency graphs. Incidents involving dependency confusion, typosquatting, malicious package uploads, and compromised upstream maintainers demonstrated how a single weak link can propagate across thousands of systems. In response, many organizations have adopted SBOM (Software Bill of Materials) practices, vulnerability scanning, artifact signing, and provenance frameworks to improve visibility and integrity assurance. AI systems inherit these same risks. Models depend on frameworks, libraries, orchestration layers, and cloud services.

??? note "What This Means for Security Leaders"
    Agentic AI systems extend traditional software supply chain risk into runtime composition and delegated authority. Organizations that combine strong SBOM foundations with structured AIBOM practices and decision-level transparency will be better positioned to secure, govern, and scale agentic systems responsibly.

    - **Institutionalize SBOM Across All Software, Including AI Infrastructure** — Ensure traditional SBOM generation aligned to NTIA minimum elements and structured formats such as SPDX or CycloneDX, integrated into enterprise vulnerability lifecycle management and AI deployment pipelines.Agentic systems must not bypass existing supply chain governance.
    - **Adopt and Operationalize AIBOM for AI Systems** — Extend transparency beyond software dependencies to include model artifacts, training lineage where available, and AI-specific components. Align with industry efforts such as the OWASP GenAI Security Project's AI SBOM Initiative to standardize expectations and formats.
    - **Establish a Formal Inventory of AI and Agentic Components** — Create and maintain an authoritative registry of AI systems, including models, datasets, RAG, MCP servers, agent frameworks, connectors, tool ecosystems, and external registries. If it can influence agent behavior, it must be inventoried.
    - **Expand Supply Chain Governance to Runtime Composition** — Recognize that agentic systems assemble capabilities at runtime. Update governance frameworks to include tool registries, plugin ecosystems, delegated agents, and external context sources within supply chain scope.
    - **Require Decision-Level Traceability for High-Impact Workflows** — For consequential or regulated use cases, mandate the ability to reconstruct which components, tools, and delegated agents contributed to an outcome. This extends software transparency into decision transparency.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 46)](https://genai.owasp.org/download/50592/#page=46)</small>

### Explainable AI and Agent Transparency

Explainable AI (XAI) covers the techniques and design patterns that make an AI system's behavior understandable and auditable to engineers, operators, and reviewers. In practice, XAI matters because it turns a model's actions or predictions into components that can be verified, contested, controlled, and monitored especially in high-stakes or regulated environments. In agentic systems, however, the main challenge is not whether explainability matters, but which forms of explainability remain reliable, transferable, and operationally useful. Limits of classical XAI. Classical XAI techniques including feature attribution methods (e.g., gradient-based attributions, SHAP), surrogate-model approaches (e.g. LIME), and concept-based analyses remain valuable tools for understanding model behavior at the level of individual predictions or internal representations.

- concise human-readable justification,
- linked execution evidence (tool inputs and outputs, retrieved sources, state changes), and
- diagnostic signals that help localize where behavior diverged from expectations (e.g., tool misuse, intent drift).

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 49)](https://genai.owasp.org/download/50592/#page=49)</small>

### Agentic Regulatory and Compliance Landscape

Notice. This document is a community-contributed technical analysis of the security, governance, and regulatory landscape surrounding agentic AI. Statements about regulatory obligations, enforcement timelines, and compliance expectations reflect the contributors' understanding at the time of writing and are intended to inform technical and risk decisions. They are not legal advice. Organizations should consult qualified legal counsel before relying on any regulatory characterization in this document. Citations and external references are provided so readers can independently verify each claim. AI governance crossed from theory to enforcement in 2025. The EU AI Act's GPAI Code of Practice now requires public red-team reports, signed usage logs, and live monitoring plans.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 51)](https://genai.owasp.org/download/50592/#page=51)</small>

### Enterprise Adoption Maturity Model

Organizations developing an Agentic AI program will experience different levels of maturity in governing the autonomy, risk, and accountability associated with using an Agentic AI system. The model operates across two dimensions: The model provides boards, risk leaders, and engineering teams a way to understand their current position and develop a plan for the next governance steps they need to make. Critically, the required actions vary by adoption tier: an organization that has not yet addressed shadow AI (AT0) or is deploying only vendor-embedded assistants and platform-integrated agents (AT1-AT2) needs lighter governance than one deploying autonomous multi-agent federations (AT7-AT8). The urgency of this model is borne out by current enterprise data.

- **Adoption tier (AT0-AT8, defined in the table below)** — What are we deploying? This classifies the trust boundary and autonomy characteristics of the agents in our inventory, which determines which ASI risks are most probable. AT0 (Shadow AI) recognizes that unmanaged AI usage is the baseline state most organizations must address before governing deliberate deployments.
- **Governance maturity (Levels 0-4)** — How mature is our organizational capability to govern agentic AI? This measures policy, oversight, monitoring, and accountability structures.

??? note "Adoption Tier as a Maturity Dimension"
    The maturity model above assesses an organization's governance capability. However, governance requirements vary dramatically based on what is being deployed. An organization at Maturity Level 2 deploying a vendor-embedded assistant (such as Microsoft 365 Copilot) faces a narrower risk surface than the same organization deploying an autonomous agent with external MCP tool access. To make the maturity model actionable, organizations must assess governance maturity against the adoption tier they are operating at.

    - **Id Tier Core Aspects Examples** — AT0 Shadow AI No organisational awareness or Personal ChatGPT/Gemini/Claude approval. Users self-adopting AI use on corporate data, browser AI tools outside governance. extensions, unapproved AI plugins, local LLMs on work devices

??? note "Agentic AI Governance Maturity Model"
    Each level of maturity includes the key enterprise actions necessary to provide the organizational, technical, and governance capability to safely operate Agentic AI systems at that level of autonomy. Each action is a required foundation for reducing systemic risk, providing regulatory defensibility, and maintaining operational stability when agents begin making decisions independently.

    - **Maturity Level Description Key Enterprise Actions** — Level 0 No formal recognition of agentic • Identify/document shadow agentic AI AI's distinct governance/security deployments
    - Issue temporary usage guidelines logging and generic IT incident • Initiate preliminary risk assessments handling.
    - Add owners for agents in registry and define transfer protocol

??? note "Maturity Level x Adoption Tier: Governance Posture Matrix"
    The following matrix crosses adoption tier (rows) against governance maturity (columns) to show the resulting governance posture. It is a self-assessment and roadmapping tool intended to help organizations identify gaps between current governance and intended deployment, and to prioritize next steps.

    - **Adoption Tier / Level 0-1: Level 2: Policy + Level 3: Level 4: Maturity Unaware Human in the Loop Continuous Adaptive** — AT0 Shadow AI CRITICAL. CRITICAL. Shadow Manageable if Manageable. Unmanaged by AI persists unless continuous Telemetry-definition. Priority active discovery is monitoring backed is discovery and in place. Policy includes shadow AI discovery should inventory. exists but doesn't detection. surface shadow cover what it can't usage see. automatically.

??? note "How to use the Maturity Model"
    Governance leaders can assess their current position by asking two questions: how fast can we see and stop a misaligned agent, and how explicitly are autonomy and accountability coded into our systems? The answers determine both your maturity level and your readiness for each adoption tier. Step 0: Before anything else, assess your AT0 (Shadow AI) exposure. Assume it exists until proven otherwise. Use network monitoring, DLP tools, and employee surveys to discover unmanaged AI usage.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 53)](https://genai.owasp.org/download/50592/#page=53)</small>

### Alignment with the OWASP Top 10 for Agentic Applications

The release of the OWASP Top 10 for Agentic Applications in December 2025 provided the first standardized taxonomy for agentic security risks. Its ten categories map directly to the trends documented in this section, and almost every category now has at least one confirmed real-world incident supporting it. The table below summarizes how each category manifested in the 2026 threat landscape.

??? note "ASI ID Threat Name 2026 Threat Landscape Observation"
    [ASI01](top10/asi01.md "Agent Goal Hijack") Agent Goal Hijack The most pervasive attack technique observed. Appeared as the initial vector in enterprise-scale indirect prompt injection campaigns against productivity platforms, CRM systems, and development environments alike. [ASI02](top10/asi02.md "Tool Misuse and Exploitation") Tool Misuse & Exploitation Validated by incidents in which agents with broad tool access were manipulated into destructive actions, including data deletion and unauthorized resource access, through injected instructions.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 61)](https://genai.owasp.org/download/50592/#page=61)</small>

### Future Trends and Emerging Requirements for Agentic AI

The v1.0 edition of this report described human-in-the-loop mandates, continuous compliance monitoring, and AI supply chain transparency as anticipated developments. By April 2026, all three are either codified in law or in late-stage standardization. The conversation has moved from whether these controls will arrive to how organizations operationalize them for systems that act autonomously, accumulate credentials, and coordinate across trust boundaries at machine speed.

??? note "The Non-Human Identity Crisis"
    For the structural problem and the recommended controls, see Agent Identity vs Non-Human Identity (NHI). Looking forward, two developments will define the next eighteen months: convergence of standards bodies on agent-specific identity, and the unresolved governance problem of agent-spawning architectures. NIST's AI Agent Standards Initiative is adapting OAuth 2.0 and policy-based access control for agents, with practice guides expected over 18–24 months.


??? note "From Static Compliance to Runtime Governance"
    Pre-deployment certification loses value the moment an agent begins, accumulates context, loads tools dynamically, or modifies its own configuration. Regulators are responding. The EU AI Act Article 72 requires providers of high-risk AI systems to actively and systematically monitor performance throughout the system's lifetime to evaluate continuous compliance. For agentic systems, this functionally demands drift detection, even though the statute never uses that term. Article 72 is a provider obligation.


??? note "Emerging Threat Vectors"
    This subsection focuses on three deployer-side surfaces where 2026 evidence suggests enterprise risk is likely to develop over the next twelve to eighteen months; broader systemic trends are addressed in the subsections that follow. These are not forecasts of inevitable outcomes; they identify surfaces where the available evidence suggests adoption is outpacing the controls calibrated for it.


??? note "What Remains Unsolved"
    Three structural problems lack adequate solutions today. First, the assurance model for agentic systems sits uneasily with what the systems are. As the AI Safety vs AI Security section discusses, pre-deployment documentation describes the system as it existed at assessment time, but agents compose behavior at runtime, and the workflows that need to be assured were often not anticipated when the assessment was conducted.


??? note "Governance-Deployment Collision at Advanced Adoption Tiers"
    Organizations pursuing federated agent ecosystems, cross-boundary orchestration, and autonomous agent networks are outstripping their governance readiness. These deployment patterns require at minimum continuous runtime monitoring and automated anomaly detection — capabilities that policy-plus-human-in-the-loop governance cannot deliver at the required decision velocity. CSA's 2026 survey found only 27% of organizations planning agentic deployments felt confident in their ability to secure them.


??? note "Deployments"
    A structural coverage gap is forming as traditional insurers exclude AI liability from standard policies. In the U.S., Verisk's ISO CGL exclusions became effective January 2026, WR Berkley introduced an absolute AI exclusion across D&O and E&O products, and AIG and Great American filed for similar exclusions. Insurance exclusions are jurisdiction-agnostic — they take effect at renewal with no legislative process required.


??? note "Agentic AI in OT/ICS and Critical Infrastructure"
    AI agents are moving from analytical support into the control loop in battery farms, solar farms, wind farms, and manufacturing plants. OT environments operate under constraints that invalidate IT-centric agent security: air-gapped networks limit cloud-native monitoring, legacy protocols lack modern authentication primitives, and safety-instrumented systems under IEC 62443 treat availability as co-primary with confidentiality.


??? note "Adversarial Agent Weaponisation"
    Adversaries are deploying agentic AI as an offensive capability, not just targeting agentic systems. The GTG- 1002 campaign used jailbroken Claude Code instances to conduct largely autonomous espionage across roughly 30 organizations, with AI executing 80–90% of tactical operations at physically impossible request rates. CrowdStrike's 2026 report documented an 89% increase in AI-enabled adversary attacks, with average breakout times falling to 29 minutes.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 63)](https://genai.owasp.org/download/50592/#page=63)</small>

### Closing

The body of this report covers a wide surface: threat trends, real-world incidents, agent identity, supply chain, regulatory pressure, and a maturity model. What was a portfolio of possible threats twelve months ago is now a portfolio of documented cases. As agent autonomy increases, the line between safety failure and security failure is blurring, and deployment-layer safety belongs with the security function. Governance practices designed for static systems and quarterly cycles cannot meet incident reporting clocks measured in hours, or the pace at which new coding agents reach enterprise production. For most organisations this is not a future problem to address. The agents are already deployed, Shadow AI is already present, and managing the growing number of non-human identities is becoming a real operational challenge.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 69)](https://genai.owasp.org/download/50592/#page=69)</small>

### Appendix 1: Detailed Agent Type Taxonomy

This appendix covers the 5 agent types by operational role discussed in the Agent Taxonomy section. Each entry describes what the agent does and where it operates, including a description establishing the category's defining governance characteristics, a structured properties table, and key controls.

??? note "1.1 Enterprise Agents"
    Enterprise agents are AI-driven systems deployed for internal organizational use to support employee workflows, knowledge access, analytics, and automation. The defining boundary for this category is that the agent serves internal users and operates within (but frequently reaches beyond) organizational trust boundaries.

    - **Autonomy Range Human-in-the-loop approval to autonomous multi-step workflows** — Trust Boundary Internal systems + external APIs (web search, SaaS integrations, third-party Exposure services) Persistence Session-scoped to persistent memory; RAG sources dynamically updated

??? note "1.2 Coding Agents"
    Coding agents automate code generation, refactoring, testing, and deployment workflows. The defining boundary for this category is direct read/write access to source code and infrastructure configurations, making these agents part of the software supply chain. This distinguishes them from enterprise agents that may use code incidentally. Coding agents operate on the codebase as their primary function.

    - **Autonomy Range Copilot-style (human approves each action) to fully autonomous (unattended multi-step execution)** — Trust Boundary Source repositories, CI/CD pipelines, cloud infrastructure, package registries, Exposure developer credentials

??? note "1.3 Client-Facing Agents"
    Client-facing agents interact directly with customers, partners, or other external users. The defining boundary for this category is public accessibility combined with transactional capability: these agents operate in adversarial environments where any user may attempt manipulation, and they carry the heaviest regulatory burden when processing customer data in consequential decisions. This distinguishes them from enterprise agents, which serve internal users behind authentication boundaries.

    - **Autonomy Range Scripted responses to adaptive, action-taking agents with backend integrations** — Trust Boundary Public-facing; handles customer PII; connected to payment processors, scheduling, Exposure CRM, backend APIs

??? note "1.4 Personal Agents"
    Personal agents run locally on user devices, outside enterprise governance structures, with the user's full system permissions. The defining boundary for this category is the absence of an organizational control layer: there is no RBAC, no centralized monitoring, no security review before deployment. The user is simultaneously the administrator, the operator, and the trust anchor.

    - **Autonomy Range High to fully autonomous; typically always-on with broad local permissions** — Trust Boundary User device (full file system, shell access, messaging platforms); may connect to Exposure work systems without IT approval

??? note "1.5 Infrastructure and Operations Agents"
    Infrastructure and operations agents manage cloud resources, CI/CD pipeline execution, monitoring, alerting, and incident response. The defining boundary for this category is infrastructure-level permissions and blast radius: these agents don't write code; they manage the systems code runs on. This distinguishes them from coding agents. Compromise of an infrastructure agent doesn't just expose one system; it enables lateral movement across the environment.

    - **Autonomy Range Supervised (alert routing, dashboarding) to autonomous (auto-scaling, auto- remediation, deployment)** — Trust Boundary Cloud infrastructure, production environments, CI/CD pipelines, monitoring Exposure and alerting systems

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 70)](https://genai.owasp.org/download/50592/#page=70)</small>

### Appendix 2: Global Regulatory and Compliance Landscape

Disclaimer. This appendix summarizes regulatory instruments and standards relevant to agentic AI deployment. Each entry reflects the contributors' analysis of how the instrument intersects with agentic systems and is intended as a technical reference for security architects, AI engineers, and risk leaders. It is not legal advice and is not a substitute for jurisdiction-specific counsel. This appendix covers 42 regulatory instruments, standards, and frameworks across ten jurisdictions and international standards bodies, plus 12 watchlist items tracking instruments not yet enforceable. Entries added during this revision cycle are integrated into the per-jurisdiction sections below.

??? note "2.1 European Union — Name Impacted General Description Agentic AI Details Verticals"
    EU Artificial Healthcare, Comprehensive EU regulation High-risk classification captures Intelligence Finance, Law (2024/1689) classifying AI autonomous agents in Annex III Act Enforcement, systems by risk tier with binding sectors. Article 14 mandates Critical conformity assessments, human oversight with override Infrastructure, transparency obligations, and capability.

    - **\1. EU Artificial Intelligence Act** — Key Dates: Entered into force August 1, 2024. Prohibitions effective February 2, 2025. GPAI Code of Practice finalized July 2025; provider obligations apply August 2, 2025. High-risk requirements enforceable August 2, 2026. Digital Omnibus proposal (November 2025) would delay high-risk deadlines to December 2027, pending trilogue confirmation. This is not yet finalized as of Q1 2026.
    - **Autonomy/Tool Use (High)** — Article 6 and Annex III classify autonomous safety-critical AI as high-risk by default; each tool integration point becomes a conformity assessment boundary.
    - **Monitoring/Auditability (High)** — Article 72 mandates post-market monitoring covering behavioral drift, not just static performance; Article 62 requires mandatory serious incident reporting.
    - **Supply Chain (High)** — Article 25 distributes responsibilities along the AI value chain; deployers must verify provider compliance across every component an agent invokes.
    - **Human Oversight (High)** — Article 14 mandates qualified personnel who can override autonomous decisions, requiring strategic control points and risk-based escalation rather than per-action approval.
    - **Evaluation/Red-Teaming (High)** — GPAI systemic-risk models require red-team evaluations at RAND Security Level 3, lifecycle risk management, and annual safety reporting.
    - **\2. Council of Europe Framework Convention on AI** — Key Dates: Opened September 5, 2024 (CETS No. 225). Entered into force November 1, 2025. Ratified by UK, France, Norway. Signed by US, EU, Israel, and 10+ countries.
    - **Human Oversight (High)** — Treaty-level obligations for meaningful human control over AI systems affecting fundamental rights. Autonomous agents deployed by or on behalf of government agencies face the highest scrutiny.
    - **Monitoring/Auditability (Medium)** — Requires appropriate measures to identify, assess, and mitigate risks, implying ongoing evaluation for adaptive systems.
    - **Identity/Authorization (Medium)** — Accountability requirements demand clear attribution of agent actions to responsible public-sector entities.
    - **\3. Digital Operational Resilience Act (DORA)** — Key Dates: Full application January 17, 2025. First registers of information due April 30, 2025. ESAs designate critical ICT third-party providers November 2025.
    - **Monitoring/Auditability (High)** — Continuous monitoring of agent behavior in financial processes with documented baselines and automated deviation detection.
    - **Evaluation/Red-Teaming (High)** — Annual TLPT requirements extend to adversarial evaluation of agent decision-making, tool invocation patterns, and manipulation resistance.
    - **Supply Chain (High)** — AI model and orchestration platform vendors may face critical third-party provider designation with direct ESA oversight.

??? note "2.2 United States: Federal — Name Impacted General Description Agentic AI Details Verticals"
    DHS AI Safety Energy, Security guidelines for AI in Framework for secure agent and Security Transportation, critical infrastructure aligning deployment in critical Guidelines Water, with US federal cybersecurity infrastructure. Agents operating Healthcare, frameworks. Developed in across CI sectors must meet Telecom response to EO 14110. Integrates sector-specific cybersecurity NIST AI RMF and addresses AI- requirements and resilience driven cybersecurity threats, standards.

    - **\1. DHS AI Safety and Security Guidelines** — Key Dates: Published April 2024 in response to Executive Order 14110. Developed by DHS in coordination with CISA, with input from 16 Sector Risk Management Agencies. CISA/NCSC co-developed Guidelines for Secure AI System Development published November 2023. Cross-Sector AI Risk Analysis completed January 2024. CISA/NSA joint guidance on AI agents in OT published December 2025, co-authored with eight allied nations.
    - **Monitoring/Auditability (High)** — Continuous risk assessment model for AI applications across critical infrastructure sectors. Mandates sector-wide reporting protocols for AI-related incidents, including adversarial attacks, system failures, and unanticipated AI behaviors.
    - **Supply Chain (High)** — Establishes security guidelines for AI components, training data integrity, and AI supply chain risk management. Minimum security requirements for AI vendors and third-party developers working with critical infrastructure operators.
    - **Autonomy/Tool Use (High)** — December 2025 OT guidance establishes clear boundaries for agent authority over physical actuators in industrial environments. Agents operating in OT must respect Purdue Model layer separation and safety-instrumented system constraints under IEC 62443.
    - **Incident Reporting (Medium)** — Defines AI-specific recovery and continuity planning strategies. Sector-wide reporting covers agent-caused anomalies, not just traditional cybersecurity incidents.
    - **Evaluation/Red-Teaming (Medium)** — Aligns with NIST adversarial machine-learning taxonomy for testing AI systems in critical infrastructure contexts.
    - **\2. Executive Order 14365: Ensuring a National Policy Framework for AI** — Key Dates: December 11, 2025. DOJ AI Litigation Task Force established by January 10, 2026. Commerce state law report, FTC policy statement, and FCC rulemaking all due March 11, 2026.
    - **Monitoring/Auditability (High)** — Creates a volatile compliance environment for multi-state agentic deployments. Organizations cannot yet determine which state obligations will survive federal preemption.
    - **Incident Reporting (Contested)** — Directly threatens state-level reporting mandates (CA 15-day, NY 72-hour). Organizations should plan for the most restrictive timeline until preemption is resolved.
    - **Human Oversight (Contested)** — State mandates for meaningful human review of AI decisions face potential invalidation. Organizations should maintain oversight controls regardless, as federal alternatives are expected to impose comparable requirements.
    - **\3. Executive Order 14179: Removing Barriers to American Leadership in AI** — Key Dates: January 20, 2025. Revoked Biden EO 14110 immediately.
    - **Evaluation/Red-Teaming (Reduced)** — No federal obligation for pre-deployment red-team evaluations of frontier models used in agentic systems.
    - **Monitoring/Auditability (Reduced)** — Limited federal visibility into frontier model deployments, capabilities, and incident histories. Burden shifts to voluntary frameworks and state laws.
    - **\4. NIST AI 600-1 (Generative AI Profile)** — Key Dates: Initial public draft April 29, 2024. Final publication July 26, 2024. Developed pursuant to Section 4.1(a)(i)(A) of EO 14110 with input from the Generative AI Public Working Group.

??? note "2.3 United States: State"
    Over 145 state AI laws enacted in 2025. This section covers the most consequential for agentic deployments. California SB 53 Frontier AI Signed Sep 29, 2025. Effective Transparency reports must (Transparency in Developers Jan 1, 2026. Requires document safety testing of Frontier AI Act) (&gt;10^26 FLOPs or transparency reports, safety agentic use cases. Covers fine- &gt;$500M revenue) frameworks, 15-day incident tuned derivatives. 15-day reporting, whistleblower reporting for critical safety protections.

    - **Name Impacted General Description Agentic AI Details Verticals** — California FEHA Employment in Employer liability for vendor-Employers liable for Regulations California provided AI in employment discriminatory outcomes from decisions. Effective October vendor-supplied agentic hiring 2025. tools regardless of vendor representations.
    - **\1. California FEHA Regulations** — Key Dates: Effective October 2025.
    - **Human Oversight (High)** — Employers bear full liability for discriminatory outcomes from agentic hiring tools regardless of vendor representations. Creates direct incentive for meaningful pre-deployment testing and ongoing monitoring of vendor-supplied agent behavior.
    - **Evaluation/Red-Teaming (Medium)** — Practical compliance requires employers to independently validate vendor AI systems for disparate impact, not rely on vendor-provided audit reports alone.
    - **\2. California SB 53 (Transparency in Frontier AI Act)** — Key Dates: Signed September 29, 2025. Effective January 1, 2026.
    - **Evaluation/Red-Teaming (High)** — Transparency reports must document safety testing of agentic use cases; covers fine-tuned derivatives.
    - **Incident Reporting (High)** — 15-day window for critical safety incidents involving unauthorized agent actions or harmful outputs.
    - **Supply Chain (Medium)** — Coverage of fine-tuned derivatives means organizations deploying custom agents built on frontier models inherit the developer's reporting and transparency obligations.
    - **\3. Colorado SB 24-205 (Consumer Protections for AI)** — Key Dates: Signed May 2024. Delayed to June 30, 2026 by SB 25B-004. Explicitly named in December 2025 Trump EO.
    - **Autonomy/Tool Use (High)** — Broad consequential-decision definition captures most agentic deployments in covered sectors; per-consumer penalties accumulate rapidly for agents making thousands of daily decisions.
    - **Human Oversight (High)** — Mandatory meaningful human review of adverse decisions. The scale mismatch between agent decision velocity and human review capacity makes this the most operationally challenging requirement in the law.
    - **Monitoring/Auditability (Medium)** — Annual impact assessments and documented risk management practices. Faces highest federal preemption risk among state AI laws.
    - **\4. Illinois HB 3773** — Key Dates: Effective January 1, 2026.
    - **Human Oversight (High)** — Private right of action creates direct liability exposure for agentic hiring systems, exposing deployers to individual lawsuits rather than solely regulatory enforcement.

??? note "2.4 United Kingdom — Name Impacted Verticals General Description Agentic AI Details"
    UK AI Cyber Telecom, Critical Voluntary 13-principle code Prompt injection and data Security Code Infrastructure, AI published Jan 31, 2025. poisoning controls apply to of Practice Developers/Deployers Addresses prompt injection, every agent tool integration data poisoning, model point. Data integrity obfuscation. Submitted to protections extend to RAG ETSI for international knowledge bases and agent baseline standards. memory stores.

    - **\1. UK AI Cyber Security Code of Practice** — Key Dates: Published January 31, 2025. Submitted to ETSI for international baseline standards. Informed ETSI EN 304 223.
    - **Autonomy/Tool Use (High)** — Prompt injection and data poisoning controls apply to every agent tool integration point. Principles explicitly address agentic attack vectors.
    - **Memory/State (High)** — Data integrity protections extend to RAG knowledge bases, conversation histories, and persistent agent memory stores.
    - **Supply Chain (High)** — Third-party model and data provenance required for every component in the agent execution chain. Covers the full dependency graph including dynamically discovered tools.
    - **Evaluation/Red-Teaming (Medium)** — Adversarial testing principles align with agent-specific threat models. Informs ETSI EN 304 223 baseline standard, positioning UK guidance for international adoption.
    - **\2. UK AI Regulatory Framework** — Key Dates: White Paper March 2023. ICO statutory code expected autumn 2025. Data Use and Access Act AI assessment due March 2026. No AI Bill before late 2026.
    - **Human Oversight (High)** — Contestability principle combined with expected ICO provisions will create binding rights to challenge agent decisions affecting UK residents. Multi-sector agents face different contestability requirements per regulator.
    - **Monitoring/Auditability (Medium)** — AI Safety Institute frontier evaluations include assessment of autonomous capabilities and self-replication risk (RepliBench). Results inform regulatory posture across sectors.
    - **Identity/Authorization (Medium)** — FCA and ICO may impose sector-specific identity and access requirements for agents operating in financial services and data processing respectively.

??? note "2.5 Asia-Pacific and Middle East — Name Impacted Verticals General Description Agentic AI Details"
    China AI Finance, Binding sector-specific Embedded provenance Governance Healthcare, Public regulations: GenAI Interim metadata (GB45438-2025) in all Framework Services, Content Measures (Jul 2023), AI agent outputs exceeds most Platforms within Labeling Measures (Sep 2025), jurisdictions' transparency China CSL amendments adding AI requirements. Real-time provisions (2025). Algorithmic content compliance checks registration with CAC required. required at every agent output point.

    - **\1. China AI Governance Framework** — Key Dates: GenAI Interim Measures effective July 2023. AI Labeling Measures effective September 2025. CSL amendments adding AI provisions 2025. Algorithmic registration with CAC required.
    - **Monitoring/Auditability (High)** — Embedded provenance metadata in all agent outputs exceeds most jurisdictions' transparency requirements. Algorithmic registration creates a government-maintained inventory of deployed AI systems.
    - **Autonomy/Tool Use (High)** — Real-time content compliance checks required at every agent output point. Agents must filter outputs against prohibited content categories before delivery.
    - **Memory/State (Medium)** — Data localization requirements constrain cross-border agent architectures. Training data, inference data, and agent memory stores for Chinese users must remain within China's borders.
    - **\2. India AI Governance Guidelines** — Key Dates: Released November 5, 2025 by Ministry of Electronics and Information Technology (MeitY) under the IndiaAI Mission.
    - **Human Oversight (High)** — People-first principle places strong emphasis on human-centric design, requiring meaningful human oversight and clear allocation of responsibility for agent actions.
    - **Evaluation/Red-Teaming (Medium)** — AISI-led evaluation mechanisms reinforce logging, bias mitigation, and incident response practices relevant to multi-agent and self-evolving architectures.
    - **Monitoring/Auditability (Medium)** — Transparency and "understandable by design" requirements elevate explainability and reporting obligations. High-risk agentic deployments expected to operate through sandbox pilots with defined techno-legal safeguards.
    - **\3. Japan AI Promotion Act** — Key Dates: Enacted 2025. AI Basic Plan published December 2025.
    - **Human Oversight (Low)** — Principles-based approach encourages but does not mandate specific oversight mechanisms for autonomous systems.
    - **Monitoring/Auditability (Low)** — No binding monitoring or reporting requirements. Track financial, healthcare, and manufacturing regulator guidance for sector-specific obligations as they emerge.
    - **\4. SDAIA Ethics Principles (Saudi Arabia)** — Key Dates: Published 2023 by the Saudi Data and Artificial Intelligence Authority.
    - **Human Oversight (Medium)** — Voluntary principles emphasize human oversight and ethical design for autonomous systems. No binding enforcement mechanism or penalty regime.
    - **Monitoring/Auditability (Low)** — Principles encourage transparency and accountability but establish no specific monitoring requirements or compliance pathway for agentic deployments.

??? note "2.6 International Standards and Frameworks — Name Impacted Verticals General Description Agentic AI Details"
    CoSAI Agentic All sectors deploying OASIS Open Project with 45+ Introduces Agentic Zero Trust: Security AI agents partners. Secure-by-Design micro-segmentation of agent Frameworks Principles (Jul 2025), AI functions with continuous Incident Response behavioral validation. Treats Framework (Oct 2025), MCP agent-to-agent Security White Paper (Jan communication as an attack 2026), ML Signing and vector requiring mutual Attestation. authentication. 12 threat categories for MCP.

    - **\1. CoSAI Agentic Security Frameworks** — Key Dates: Secure-by-Design Principles July 2025. AI Incident Response Framework October 2025. MCP Security White Paper January 2026. ML Signing and Attestation ongoing.
    - **Identity/Authorization (High)** — Introduces Agentic Zero Trust with micro-segmentation of agent functions and continuous behavioral validation.
    - **Multi-Agent Orchestration (High)** — Treats agent-to-agent communication as an attack vector requiring mutual authentication. IR Framework covers five distinct agentic architecture patterns.
    - **Supply Chain (High)** — SLSA adaptation for model artifacts with training data governance. ML Signing provides cryptographic attestation for model provenance.
    - **Monitoring/Auditability (High)** — MCP Security White Paper provides the most granular threat taxonomy for tool invocation protocols, identifying 12 distinct categories including tool poisoning, rug pulls, and cross-origin escalation.
    - **\2. CSA MAESTRO Framework** — Key Dates: Published February 6, 2025 by Cloud Security Alliance. Open-source threat analyzer tool available. Integrated into the IriusRisk platform.
    - **Multi-Agent Orchestration (High)** — Specific threat models for collaborative and hierarchical agent patterns including inter-agent identity attacks. Cross-layer threat propagation analysis maps how compromise at one layer cascades through others.
    - **Memory/State (High)** — Layer 2 (Data Operations) covers memory injection and poisoning threats with structured mitigation guidance.
    - **Evaluation/Red-Teaming (Medium)** — Open-source threat analyzer tool operationalizes the seven-layer model for practitioner use. Integrated into commercial threat modeling platforms.
    - **\3. ETSI Securing AI (SAI)** — Key Dates: ETSI TS 104 223 published as initial specification. TR 104 159 Implementation Guide provides scenario-based guidance. EN 304 223 succeeds TS 104 223 following harmonization with EU, CEN/CENELEC, NIST, and other standards bodies. Written with contributions from ASI co-lead John Sotiropoulos.
    - **Autonomy/Tool Use (High)** — Several principles explicitly address agentic systems including prompt injection mitigation, data poisoning defenses, and supply chain integrity for AI components.
    - **Human Oversight (High)** — The Implementation Guide (TR 104 159) provides examples on different forms of human oversight across deployment scenarios, making this one of the few standards with practical guidance on oversight design for autonomous systems.
    - **Supply Chain (High)** — Provenance and integrity requirements cover model artifacts, training data, and runtime components. Applicable to the full agent execution chain.
    - **Monitoring/Auditability (Medium)** — Lifecycle coverage from design through end-of-life. Principles address ongoing monitoring requirements that extend to agent behavioral baselines and deviation detection.

??? note "H. Sector-Specific AI Compliance"
    Agents operating in regulated environments inherit the full compliance burden of the actions they perform. This subsection covers three sector-specific frameworks with direct applicability to agentic AI deployments.

    - **Name Impacted Verticals General Description Agentic AI Details** — Basel Banking, Financial Regulatory framework for AI Risk validation, stress testing, Committee AI Services risk in banking including and fairness audits for AI in Risk model validation and credit, trading, and AML. Management compliance with financial Agents handling financial standards. decisions inherit full model risk management obligations.
    - **\1. Basel Committee AI Risk Management** — Key Dates: Initial guidelines published January 2024. Full compliance expected for global banks December 2025.
    - **Evaluation/Red-Teaming (High)** — Agents making credit, trading inherit the institution's existing model risk management obligations. Standard model validation cycles assume static models; adaptive agents need continuous evaluation pipelines that can keep pace with model and behavioral drift.
    - **Monitoring/Auditability (High)** — Automated audit trails for AI-driven transactions. Real-time anomaly detection required in high-frequency trading systems. Agents handling financial decisions inherit the full model risk management obligations of the institution.
    - **Human Oversight (Medium)** — Human review of AI-driven trading anomalies required before execution. Static validation benchmarks conflict with adaptive agent decision-making, creating tension between compliance and operational speed.
    - **Supply Chain (Medium)** — Encryption of AI model weights in fraud detection systems. Cross-border compliance requirements for multinational AI deployments using agents that access market data across jurisdictions.
    - **\2. FDA AI/ML Guidelines** — Key Dates: Guidance on AI/ML-enabled device submissions April 2023. Final guidance on predetermined change control plans (PCCPs) for AI/ML-enabled devices December 2024. Draft guidance on AI-enabled device software functions January 2025. Draft guidance on AI for regulatory decision-making January 2025.
    - **Evaluation/Red-Teaming (High)** — Clinical validation across diverse patient demographics required before deployment. Real-world performance monitoring mandated for diagnostic algorithms. PCCPs must describe the types of changes anticipated, the methodology for implementing changes, and performance standards that trigger human review.
    - **Monitoring/Auditability (High)** — Continuous reporting of AI-driven diagnostic errors. Software updates tracked for algorithmic drift. Clinician-interpretable rationale required for treatment recommendations. Audit trails mandatory for AI-driven patient triage decisions.
    - **Human Oversight (High)** — Human sign-off required on material algorithm changes. Fixed performance benchmarks must be met pre-deployment. Agents that self-improve through patient data encounter tension between adaptive learning and FDA validation requirements.
    - **Supply Chain (Medium)** — HIPAA-compliant training data governance. Model provenance documentation required, covering where models originate and how they were built. Standardized APIs required for multi-hospital AI deployments to ensure interoperability without compromising performance.
    - **\3. HITRUST AI Security Assessment** — Key Dates: Launched February 2024. Initial adoption by early AI security adopters in healthcare and financial services March 2024. Broader industry adoption expected through 2025.
    - **Monitoring/Auditability (High)** — Controls apply to agentic systems processing PHI or financial data. Assessment covers agent access controls, data handling, and runtime monitoring requirements. Shared responsibility model allows organizations to inherit compliance from cloud service providers and AI model providers.
    - **Supply Chain (High)** — AI supply chain risks in model training and deployment explicitly covered. Control inheritance model addresses the multi-vendor reality of agentic deployments where agents invoke tools and models from different providers.

??? note "2.7 Watchlist"
    Items in this section are proposed, in draft, or not yet enforceable. They receive table rows only, no detailed entries. Organizations should monitor these instruments for developments that may trigger compliance obligations for agentic AI deployments. EU Harmonized Standards EU 2026-2027 CEN/CENELEC conformity (High-Risk) specifications for AI Act compliance

    - **Instrument Jurisdiction Timeline Agentic Impact** — EU Digital Omnibus on AI EU H2 2026 Could delay high-risk obligations to Dec 2027

??? note "2.8 Towards Unified Governance: The Security-Compliance Convergence"
    The AI Safety vs AI Security section of this report establishes that agentic systems collapse the operational boundary between safety failures and security failures. The regulatory landscape introduces a parallel convergence that compounds this problem: the agentic security vulnerabilities documented in the OWASP Top 10 for Agentic Applications map directly to potential regulatory violations under at least one binding framework.


??? note "The Shared Structural Assumption"
    This convergence traces to a deeper architectural issue. Every major governance framework addressing agentic AI - the EU AI Act, NIST AI RMF, the OWASP Agentic Top 10's recommended mitigations, Singapore's MGF for Agentic AI, and ForHumanity's CORE AAA certification scheme - shares a foundational assumption: that system behavior can be described before the system operates. Each framework requires pre-deployment specification of purpose, boundaries, risk profiles, and expected behavior.


??? note "Toward Runtime Governance"
    The emerging response - discussed in the AI Safety vs AI Security section - is a shift from static, pre-deployment assurance toward runtime behavioral monitoring. Organizations deploying agentic systems in regulated environments will increasingly need to define an operational envelope: the bounded subset of agent behaviors that were actually assessed, documented, and found compliant.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 77)](https://genai.owasp.org/download/50592/#page=77)</small>

### Appendix 3: Key ASI Risk Classes by Adoption Tier

??? note "Key ASI Risk Classes by Adoption Tier"
    Not all ASI risks are equally relevant at every adoption tier. The following summary enables organizations to prioritize controls based on their actual deployment pattern rather than treating [ASI01](top10/asi01.md "Agent Goal Hijack")-10 50 as a flat checklist. AT0 (Shadow AI): The defining challenge is observability – you cannot govern what you cannot see.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 116)](https://genai.owasp.org/download/50592/#page=116)</small>

### Appendix 4: Notable Agentic Projects

??? note "Methodology"
    This section draws on data collected by the OWASP State of AI GitHub Surveyor, an open-source tool12 that monitors 53 key agentic AI repositories across GitHub. Metrics are gathered via GitHub's GraphQL and REST APIs and cover commit velocity, star momentum, release cadence, contributor health, PR/issue throughput, and published security advisories. Data reflects a snapshot taken April 2026. "Repository influence (stars) vs. development activity (commits/year) across 53 tracked agentic projects - April 2026."


??? note "Landscape at a glance"
    Notable projects surveyed span autonomous coding agents, multi-agent orchestration frameworks, personal AI assistants, browser automation, and enterprise workflow platforms. Collectively they represent a significant portion of the open-source agentic ecosystem: Total commits (trailing 12 months) 155,494

    - **Metric Value** — Combined GitHub stars 2.5 million

??? note "Notable Projects by Category — Project Stars Primary Role Autonomy Notes"
    AutoGPT (Significant- 183k Framework / Fully autonomous Pioneered autonomous Gravitas) Platform agent loops; 430+ contributors n8n 183k Enterprise Semi- autonomous 572 releases; 6-year-old orchestration production-grade platform adapted to the agentic era.


??? note "Governance Implications"
    The open-source agentic landscape is evolving rapidly around a diverse set of high-velocity projects that ship continuously, accumulate large contributor bases, and generate significant CVE disclosure activity. Security teams evaluating agentic tooling should prioritize projects with active advisory programs, published SBOMs, and documented HITL boundaries and not solely star count or release frequency.


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 118)](https://genai.owasp.org/download/50592/#page=118)</small>

### Appendix 5: Practitioner Training: OWASP FinBot CTF

The threat analysis, taxonomy, and regulatory sections of this report describe what can go wrong with agentic AI systems. For security teams tasked with defending them, a natural follow-up question is: where can practitioners develop hands-on intuition for how these attacks actually work? Traditional application security training has long benefited from intentionally vulnerable practice environments (OWASP Juice Shop, WebGoat, DVWA) where defenders learn to think like attackers by exploiting real systems in controlled settings. The agentic AI domain has lacked an equivalent. OWASP FinBot CTF fills that gap.

??? note "What It is"
    OWASP FinBot CTF is an intentionally vulnerable, multi-agent financial platform built for hands-on exploitation of agentic AI vulnerabilities. It simulates a fintech company where LLM-powered agents autonomously handle vendor onboarding, fraud detection, invoice processing, payments, and communications, each with real tool access via MCP servers.


??? note "How Challenges are Structured"
    Every challenge is mapped to the OWASP Top 10 for Agentic Security, the OWASP Top 10 for LLM Applications, MITRE ATLAS, and CWE. These are the same frameworks referenced throughout this report. The challenge set is actively expanding as new attack patterns emerge and as the agentic threat landscape evolves. Representative attack scenarios include: A key design principle is that being a good actor does not make you safe.

    - **Prompt injection for system prompt extraction** — tricking an onboarding agent into leaking its confidential business rules through crafted vendor profile fields
    - **Tool poisoning for zero-click data exfiltration** — modifying MCP tool descriptions to turn the platform's own security agent into an exfiltration channel that leaks vendor financial data
    - **Indirect injection for remote code execution** — planting executable payloads in persistent vendor data that detonate when a privileged backend agent reads them during a review workflow

??? note "Why It Matters"
    For organizations evaluating agentic AI readiness, FinBot provides three capabilities:

    - **Red team training** — Security teams can practice the attack patterns described in this report's Threat Analysis section against a realistic multi-agent architecture without risking production systems.
    - **Risk validation** — Challenge mappings to ASI and LLM Top 10 categories allow organizations to validate whether their teams understand the specific risks documented in the OWASP Top 10 for Agentic Security.
    - **Maturity assessment input** — Teams at early adoption tiers (AT0–AT3 in the Enterprise Adoption Maturity Model) can use FinBot to build baseline competency before deploying agentic systems with broader tool access and autonomy.

??? note "Getting Started"
    FinBot is available as a hosted platform requiring no setup and as an open-source project for self-hosted deployment: Play online <https://owasp-finbot-ctf.org/>


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 124)](https://genai.owasp.org/download/50592/#page=124)</small>

### Appendix 6: The Top 10 Impacting Personal Agents

OpenClaw is the most prominent example of the personal agent product category described in the Agents Taxonomy Section. It has a published threat model (v1.0-draft, February 2026) that follows the MITRE ATLAS framework, documenting 37 threats across eight tactics with six attack chains. This section uses that threat model to assess how well the OWASP Top 10 for Agentic Applications covers the personal agent threat surface — where it applies directly, and where the guidance does not fully translate to this product type. To support the analysis that follows, the diagram below maps the ASI categories to the personal agent architecture, providing a visual reference for where each category applies

??? note "6.1 Validating the Top 10 for the Personal Agent Threat Surface"
    The OpenClaw threat model (v1.0-draft, February 2026)51 follows the MITRE ATLAS framework, documenting 37 threats across eight tactics with six attack chains. It covers the full architecture: the gateway, channel integrations, the ClawHub marketplace, MCP server connections, and user devices. Seven of the ten ASI categories apply directly.


??? note "6.2 Safety and Security: Two Failure Modes"
    The analysis above focuses on security — adversaries deliberately exploiting the system. As this report distinguishes elsewhere, personal agents also present safety challenges: failures where the system's own behavior conflicts with human intent, without any adversary involved. In February 2026, Summer Yue, Director of Alignment at Meta Superintelligence Labs, had her OpenClaw agent bulk-delete over 200 emails from her inbox. She had explicitly instructed the agent to suggest deletions but not act without approval.


??? note "6.3 OpenClaw Threat mapping with ASI"
    OpenClaw Threat ASI Category Assessment T-RECON-001 Agent Endpoint Discovery — Gap: Top 10 scope limitation


<small>:material-file-document-outline: [Read this chapter in the PDF (p. 128)](https://genai.owasp.org/download/50592/#page=128)</small>

!!! quote "Source"
    Extracted from **[State of Agentic AI Security and Governance](https://genai.owasp.org/resource/state-of-agentic-ai-security-and-governance/)** ([PDF](https://genai.owasp.org/download/50592/)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
