---
title: Agent Name Service (ANS) for Secure AI Agent Discovery v1.0
description: The proliferation of AI agents requires robust mechanisms for secure discovery. This paper introduces the Agent Name Service (ANS), a novel architecture based on DNS addressing the lack of a public agent discovery framework. ANS provides a protocol-agnostic registry mechanism that leverages Public K
---

# Agent Name Service (ANS) for Secure AI Agent Discovery v1.0

<div class="meta-row" style="--accent:#d6336c"><span class="pill">Agentic AI</span><span class="pill pill--ghost">v1.0</span><span class="pill pill--ghost">Published 2025-05-14</span><span class="pill pill--ghost">53 pages</span><span class="pill pill--ghost">9,470 words</span></div>

[:material-file-pdf-box: Download PDF](https://genai.owasp.org/download/47278/){ .md-button .md-button--primary } [:material-open-in-new: Report page](https://genai.owasp.org/resource/agent-name-service-ans-for-secure-al-agent-discovery-v1-0/){ .md-button }

!!! abstract "In one paragraph"
    The proliferation of AI agents requires robust mechanisms for secure discovery. This paper introduces the Agent Name Service (ANS), a novel architecture based on DNS addressing the lack of a public agent discovery framework. ANS provides a protocol-agnostic registry mechanism that leverages Public Key Infrastructure (PKI) certificates for verifiable agent identity and trust. The architecture features several key innovations: a formalized agent registration and renewal mechanism for lifecycle management; DNS-inspired naming conventions with capability-aware resolution; a modular Protocol Adapter Layer supporting diverse communication standards (A2A, MCP, ACP, etc.); and precisely defined algorithms for secure resolution. We implement structured communication using JSON Schema and conduct a comprehensive threat analysis of our proposal.

## :material-map-outline: Chapter map

```mermaid
flowchart LR
  R(["Agent Name Service (ANS)"])
  R --> C0["Abstract"]
  R --> C1["1. Introduction"]
  R --> C2["2. Related Work"]
  R --> C3["3. Agent Registry Architecture"]
  R --> C4["4. Request/Response Schema for ANS Name…"]
  R --> C5["5. Protocol Adapter Layer"]
  R --> C6["6. Security Analysis and Considerations"]
  R --> C7["7. Implementation Considerations"]
  R --> C8["8. Future Considerations"]
  R --> C9["Appendix A: Complete Request/Response…"]
  R --> C10["Appendix B: Glossary of Terms Agent Name…"]
  style R fill:#d6336c22,stroke:#d6336c,stroke-width:2px
```

## :material-book-open-page-variant-outline: Chapter digest

### Abstract

The proliferation of AI agents requires robust mechanisms for secure discovery. This paper introduces the Agent Name Service (ANS), a novel architecture based on DNS addressing the lack of a public agent discovery framework. ANS provides a protocol-agnostic registry mechanism that leverages Public Key Infrastructure (PKI) certificates for verifiable agent identity and trust. The architecture features several key innovations: a formalized agent registration and renewal mechanism for lifecycle management; DNS-inspired naming conventions with capability-aware resolution; a modular Protocol Adapter Layer supporting diverse communication standards (A2A, MCP, ACP, etc.); and precisely defined algorithms for secure resolution. We implement structured communication using JSON Schema and conduct a comprehensive threat analysis of our proposal.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 5)](https://genai.owasp.org/download/47278/#page=5)</small>

### 1. Introduction

Agent-to-agent communication is expected to become a significant component of internet traffic, driving the need for reliable mechanisms enabling agents to discover, verify, and securely interact with one another. Traditional service discovery, notably the Domain Name System (DNS) \[RFC 1035, 1987\], primarily maps human-readable names to network addresses and is insufficient for the dynamic, semantically rich, and security-sensitive environment of agentic AI. Enhancements like DNS-Based Service Discovery (DNS-SD) \[RFC 6763, 2013\] offer improvements but still fall short of the necessary agent capability granularity, identity verification, and lifecycle management required by autonomous agents. Furthermore, maintaining a trustworthy registry necessitates robust processes for agent registration and periodic renewal.

- **Agent2Agent (A2A) Protocol \[Surapaneni et al., 2025\]** — Developed by Google, providing a standardized protocol for inter-agent communication, aiming to bridge different agent frameworks.
- **Model Context Protocol (MCP) \[Anthropic, 2024; MCP Specification, 2025\]** — Focused on simplifying the integration of AI models with external tools and data sources.
- **Agent Communication Protocol (ACP) \[IBM Research, 2025\]** — Designed to standardize how agents communicate, enabling automation, collaboration, UI integration, and developer tooling, evolving from initial MCP concepts.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 6)](https://genai.owasp.org/download/47278/#page=6)</small>

### 2. Related Work

Traditional service discovery, like DNS \[RFC 1035, 1987\], provides essential name-to-address resolution but lacks the semantic understanding and security features needed for agentic AI. DNS-SD \[RFC 6763, 2013\] adds local service discovery capabilities but doesn't address verifiable identity or complex agentCapability matching on a global scale. Research in multi-agent systems (MAS) has explored various agent communication languages (ACLs), such as those defined by the Foundation for Intelligent Physical Agents (FIPA) \[FIPA, 2002\]. While influential, these often lack standardized, built-in security mechanisms and universally adopted transport protocols suitable for the modern internet. The emerging protocols represent significant advancements:

- A2A \[Surapaneni et al., 2025\] focuses on bridging agent ecosystems.
- MCP \[Anthropic, 2024; MCP Specification, 2025\] emphasizes context and integration of tools/data for AI models.
- ACP \[IBM Research, 2025\] targets broader agent-to-agent communication needs, including delegation and orchestration.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 7)](https://genai.owasp.org/download/47278/#page=7)</small>

### 3. Agent Registry Architecture

The proposed Agent Registry architecture provides a secure, interoperable platform for agent discovery and interaction, supporting multiple communication protocols through a modular design. Key components include:

- **Requesting Agent** — The entity initiating the agent registration process, which could be an individual, organization, or automated system seeking to register a new agent or update existing agent information in the registry.
- **Agent Registry** — A potentially distributed database for storing ACEM (Agent Credential and Entitlement Management) and DID (Decentralized Identifier) related information. This registry encompasses agent capabilities, security policies, PKI certificates, protocol-specific metadata (via protocolExtensions), and registration/renewal timestamps, supporting a comprehensive framework for agent identity, authentication, and authorization.
- **Certificate Authority (CA)** — A trusted entity issuing and managing X.509 digital certificates \[RFC 5280, 2008\] for agents, forming the root of trust.
- **Registration Authority (RA)** — Verifies agent registration/renewal requests, interacts with the CA to issue certificates based on Certificate Signing Requests (CSRs), and manages the agent lifecycle (registration, renewal, revocation). It enforces registry policies and validates the legal entity of the

??? note "Requesting Agent."
    Figure 1 illustrates the core components of the Agent Name Service (ANS) and how they interact. Imagine an Agent trying to find another agent. It starts by contacting the ANS Service, which acts like a central directory. The ANS Service relies on the Agent Registry, a specialized database containing information about all registered agents, including their capabilities, security policies, and contact details.

    - **Protocol Adapter Layer** — Translates between the registry's internal representation and protocol-specific formats (details in Section 5).
    - **Request/Response Schema** — A protocol-agnostic JSON-based schema for registry interactions (discovery, registration, etc.), incorporating PKI data and allowing protocol-specific extensions (details in Section 4).
    - **Agent Name Service (ANS)** — Enables agent discovery using human-readable, structured names, coupled with agentCapability-based resolution (details in Section 3.5).
    - **Extracting information implicitly** — since the ANSName is
    - Protocol: mcp
    - **AgentID** — sentimentAnalyzer
    - **agentCapability** — textAnalysis
    - **Provider** — ExampleCorp
    - Version: v1.0
    - Storing the description ("Analyzes sentiment of text input.") in a dedicated description field within protocolExtensions.
    - Serializing the input\_schema and output\_schema and storing them in a protocolExtensions column specific to MCP, allowing other MCP-aware agents to understand the tool's interface.
    - The actual MCP endpoint "<https://sentiment.example.com/analyze"> would be stored within the protocolExtensions, under the key mcpEndpoint.
    - **PROTOCOL ADAPTER IMPLEMENTATION VALIDATION MECHANISM SECURITY FEATURES** — Google Agent Native Implementation Agent ID card Integrity Capability attestation (Agent 2 Agent) with Google SDK verification. with ZKP

??? note "3.1 Agent Registration and Renewal"
    Maintaining registry integrity requires explicit lifecycle management: Figure 2 outlines the steps an agent takes to register with the Agent Name Service (ANS). The process begins when an Agent sends a Registration Request to the Registration Authority (RA). This request includes the agent's metadata (name, capabilities, etc.) and a Certificate Signing Request (CSR). The RA then Validates the agent's identity and information. If the validation Fails, the Registration is Rejected.

    - Registration:
    - An agent submits a registration request (conforming to the defined JSON schema) including metadata, protocol details (within protocolExtensions), and a CSR.
    - The RA validates the agent's identity and submitted information against registry policies (potentially involving automated checks or human review).
    - The RA requests a certificate from the CA using the validated CSR.
    - The issued certificate and agent information are stored in the Agent Registry.
    - Renewal:
    - Agents periodically submit renewal requests before their registration or certificate expires.
    - The RA verifies continued compliance with policies.
    - The RA requests a new certificate from the CA.
    - The agent's registration/renewal timestamp and potentially updated certificate are stored in the Registry.
    - **Deregistration/Revocation** — Agents can be deregistered, or their certificates revoked (e.g., due to key compromise), removing or flagging their entry in the registry and invalidating their certificate via standard PKI mechanisms (CRL/OCSP).
    - **Figure 2: Agent Registration Process**

??? note "3.2 PKI Integration"
    PKI \[RFC 5280, 2008\] provides the foundation for trust. Each registered agent possesses a unique PKI key pair and a corresponding digital certificate issued by the CA via the RA.

    - **Identity Verification** — The certificate binds the agent's public key to its verified identity (e.g., its ANSName, organizational affiliation). Other agents can verify signatures made with the private key using the public key in the certificate, ensuring authenticity and integrity.
    - **Trust Chain** — Certificates are validated against the trusted CA, establishing a chain of trust.
    - **Lifecycle Management** — Certificate validity is tied to the registration/renewal cycle. Revoked certificates are handled using Certificate Revocation Lists (CRLs) or the Online Certificate Status Protocol (OCSP) \[RFC 6960, 2013\].
    - **Simplification** — While PKI management can be complex, the RA/CA interaction within the registry framework aims to streamline certificate issuance and renewal for agent developers compared to manual processes.

??? note "3.3 ANS Protocol Notation"
    We introduce the following notation for defining ANS elements and operations:


??? note "3.3.1 Top Level Elements"
    - **Protocol** — Communication Protocol
    - **AgentID** — Agent Identifier
    - **agentCapability** — Agent Capability
    - **Provider** — Provider Name
    - **Version** — Version Number
    - **Extension** — Extension Metadata
    - **Cert** — Agent Certificate (X.509)
    - **Sig** — Digital Signature
    - **ANSName** — Agent Name Service Name
    - **Endpoint** — a resolvable endpoint

??? note "3.3.2 Data Types:"
    So, the top level elements have the following data types:

    - **String** — Represents a sequence of characters.
    - **Integer** — Represents an integer number.
    - **Boolean** — Represents a boolean value (true or false).
    - **Set&lt;T&gt;** — Represents a set of elements of type T.
    - **Protocol** — {a2a, mcp, acp, …} // Enumerated set of protocols
    - AgentID: String
    - agentCapability: String
    - Provider: String
    - **Version** — String (Semantic Versioning)
    - Extension: String
    - **Cert** — X.509 Certificate
    - **Sig** — Digital Signature
    - **ANSName** — String // Formatted string as defined below
    - **Endpoint** — String // Network address, service binding

??? note "3.3.3 Verification Rules — Certificate Chain Verification"
    VerifyCertChain (Cert, TrustedCA) -&gt; Boolean:

    - Get the certificate authority (CA) that signed the Cert
    - Check for Certificate Revocation status of Cert via CRL or OCSP
    - If Cert is Revoked Return False
    - If CA == TrustedCA, Return True
    - Else, recursively check CA Cert against TrustedCA
    - If no trusted CA is found in the chain, Return False
    - **Digital Signature Verification** — VerifySignature (Data, Signature, PublicKey) -&gt; Boolean:
    - Use PublicKey to decrypt the Signature
    - Hash Data using agreed upon function (e.g., SHA-256)
    - Compare the decrypted signature to the Data hash
    - If signatures are valid return True, otherwise return False

??? note "3.4 Protocol-Agnostic Communication Schema"
    We define JSON Schema \[RFC 7159, 2014\] documents for registry interactions (discovery requests/responses, registration/renewal requests/responses). This ensures structured, validatable communication. An example AgentRegistrationRequest schema:

    - **Core Fields** — Include common elements like agent communication protocol types such as a2a, mcp, and acp, etc, requesting/responding agent identifiers, timestamps, and PKI certificate details (subject, issuer, PEM representation - though referencing a secure vault is recommended for the PEM in production).
    - **protocolExtensions** — A key field within the schema acts as a container for protocol-specific data (e.g., an A2A Agent Card, MCP tool descriptions, ACP agent profiles). This allows the registry to store and query protocol-specific agentCapabilities while maintaining a common core schema.
    - **Validation** — All interactions with the registry must be validated against these schemas. (See Section 4 for more details on the schema structure).

??? note "3.5 ANS Naming Structure and Resolution"
    ANS defines a robust, protocol-agnostic mechanism for naming and resolving agents across heterogeneous agentic environments. Its principal function is to establish a uniform Endpoint format that encodes identity, agentCapability, and contextual metadata for any given agent, irrespective of the underlying transport or runtime architecture.

    - **3.5.1 Formal Naming Structure** — The ANSName is formally defined as a string constructed from the following components:
    - Protocol ∈ {a2a, mcp, acp,...}
    - AgentID, agentCapability, Provider, Version, Extension are strings.
    - Version MUST adhere to Semantic Versioning standards.
    - AgentID, agentCapability, Provider SHOULD be registered with a governance authority (similar to ICANN).
    - Extension SHOULD be used for deployment-specific or provider-defined metadata, not for core identity. In the actual implementation, a registry of reserved tokens can be used to enhance security.

??? note "3.5.2 Resolution"
    The resolution mechanism in ANS is engineered to map a fully qualified ANSName to an actionable reference, such as a network address, service binding, or detailed metadata document (Endpoint). Resolution can be achieved through distributed lookups, local resolver caches, or enterprise-specific ANS gateways, providing deployment flexibility. Critically, ANS moves beyond simple name resolution to facilitate precise agentCapability discovery.


??? note "3.5.3 Formal Resolution Algorithm"
    The ANS resolution algorithm takes an ANSName as input and returns a resolvable Endpoint or an error. Resolve(ANSName, RequestedVersionRange):

    - Parse ANSName into Protocol, AgentID, agentCapability, Provider, Version, Extension
    - Query Agent Registry for Agents with matching Protocol, AgentID, agentCapability, Provider
    - If no match found:
    - If multiple matches found:
    - EndpointRecord = GetAgentEndpointRecord(Match.AgentID)
    - Valid = VerifyAgentEndpointRecord(EndpointRecord, TrustedCA)
    - If valid == False
    - Return Endpoint
    - signatureValid = VerifySignature(EndpointRecord.data,
    - VerifySignature (Data, Signature, PublicKey) -&gt; Boolean:
    - Use PublicKey to decrypt the Signature
    - Hash Data using agreed upon function
    - Compare the decrypted signature to the Data hash
    - If signatures are valid return True, otherwise return False // Verifying Signature is implemented by each language standard library, for example: java.security.Signature

??? note "3.6 ANS Challenges and Governance"
    Deploying ANS involves addressing key challenges: Governance: Establishing policies for name allocation, dispute resolution, operational practices, and managing the trust infrastructure (CAs, RAs) is crucial for long-term stability and trustworthiness.

    - **Naming Collisions/Squatting** — Ensuring uniqueness requires a managed registration process for names, particularly &lt;AgentID&gt;, &lt;agentCapability&gt;, and &lt;Provider&gt; segments. A governance model, potentially similar to ICANN for DNS, might be needed to manage top-level agentCapabilities and provider identifiers.
    - **Scalability** — Supporting potentially billions of agents requires scalable registry storage (e.g., distributed databases, NoSQL) and efficient resolution mechanisms (e.g., distributed hash tables (DHTs), caching layers, geographically distributed resolution points).

??? note "3.7 Agent Identity"
    Agent identity within the ANS framework can include the following: Requesting Agent Responsibility: The Requesting Agent has a primary and ongoing responsibility for validating the Agent Card before every interaction. This includes:

    - **Cryptographic Identity** — The agent's PKI certificate provides a verifiable, CA-signed cryptographic identity.
    - **Logical Identity** — The ANSName provides a human-readable, structured identifier conveying agentCapability, provider, etc.
    - **Protocol-Specific Identity** — Agents may have identities within their native protocols (A2A Agent Card ID, MCP tool identifiers, ACP agent URIs), stored within the protocolExtensions.
    - **Verifiable Claims** — The registry could support attaching digitally signed attestations (e.g., compliance certifications, capability endorsements) to agent profiles.
    - **Identity linkage** — ANS ecosystem leverages the structured naming convention to establish relationships between agents. The core principle is that an agent's ANSName serves as a unique and resolvable identifier, allowing other agents or the system itself to reference it.
    - **Agent Card Validation** — The integrity of Agent Cards within the ANS ecosystem is verified through cryptographic methods, utilizing the relational patterns between agents. This process ensures that capability declarations are validated against organizational policies.
    - **Cryptographic Verification** — Verifying the Agent Card's digital signature to ensure it hasn't been tampered with.
    - **Capability Alignment** — Confirming that the agent's stated capabilities are actually what the Requesting Agent expects and needs for the intended interaction. This might involve checking specific input/output schemas or testing the agent's performance on sample tasks before relying on it for critical operations.
    - **Signature Verification** — Verifying the Agent Card's signature and the validity of the associated certificate.
    - **Policy Adherence** — Ensuring the agent's claimed capabilities and operational practices comply with broader registry policies and legal requirements.
    - **Legitimacy Checks** — Performing checks to confirm the identity and legitimacy of the agent's owner (e.g., domain validation, organizational checks).
    - **Agent Capability Attestation** — The AI agent's identity and claimed capabilities are authenticated through zero-knowledge proof methods. Specifically, ZKPs can be employed to allow an agent to prove that it possesses certain capabilities (e.g., access to specific data, the ability to perform a certain computation) without revealing how it possesses those capabilities or the underlying data itself.
    - The Agent Registry (or a verifying agent) sends the claimed "Sentiment Analysis" agent a specific challenge: a piece of text with a known sentiment.
    - The "Sentiment Analysis" agent processes the text and returns its sentiment classification (positive, negative, neutral) and a confidence score.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 8)](https://genai.owasp.org/download/47278/#page=8)</small>

### 4. Request/Response Schema for ANS Name Resolution

The following is the core JSON Schema that defines the structure for Agent Capability requests and responses.

??? note "AgentCapabilityRequest Schema:"
    { "$schema": "<http://json-schema.org/draft-07/schema#">,

    - **AgentCapabilityResponse Schema:** — {
    - Use a JSON Schema validator library for enforcement.
    - Pay attention to required fields.
    - Validate all incoming/outgoing messages against this schema.
    - Handle validation errors gracefully.
    - Monitor evolving standards (A2A, MCP, ACP) and update schemas accordingly.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 29)](https://genai.owasp.org/download/47278/#page=29)</small>

### 5. Protocol Adapter Layer

The Protocol Adapter Layer enables the registry to support diverse agent communication protocols without being tightly coupled to any single one. It acts as an intermediary between the registry's core logic/storage and the specific requirements of each protocol.

- **Modularity** — Adapters are implemented as distinct modules (e.g., plugins).
- **Functionality** — Each adapter understands how to:
- Parse protocol-specific metadata (e.g., from an A2A Agent Card) and map relevant parts into the registry's internal representation (especially within protocolExtensions).
- Extract information from the registry record to answer protocol-specific discovery queries.
- Potentially handle protocol-specific aspects of registration or validation if needed.
- Each adapter is responsible to securely implement features defined by each protocol. Some protocols have build in security, such as signed messages.
- **Translation** — Adapters primarily focus on metadata translation for discovery and registration, not on real-time message translation between protocols during agent interaction. They help agents find each other and verify identity; subsequent communication typically uses the agents' shared native protocol.
- Security aspect:
- All adapter implementations must use secure, updated libraries that are commonly used to implement the supported protocols.
- All adapter implementations must follow the security guidance by each protocol.
- Each adapter parses untrusted blobs; mandate memory-safe languages (Rust/Go) and formal test suites.

??? note "5.1 A2A Protocol Adapter"
    - Parses/stores A2A Agent Card information within protocolExtensions.
    - Enables discovery based on A2A agentCapabilities advertised in the card.
    - Facilitates finding A2A Endpoints listed in the card.

??? note "5.2 MCP Adapter"
    - Parses/stores MCP Tool and Resource descriptions within protocolExtensions.
    - Enables discovery of agents offering specific MCP tools/resources.
    - Facilitates finding MCP-compliant Endpoints.

??? note "5.3 ACP Adapter"
    Fig. 5. ANS Resolution Sequence as a Pre-Communication Step.

    - Parses/stores ACP agent profiles and agentCapability advertisements within protocolExtensions.
    - Supports discovery based on ACP roles or agentCapabilities.
    - May assist in bootstrapping ACP delegation or orchestration workflows by providing initial agent references.

??? note "5.4 Extension Points"
    Adding support for a new protocol involves creating a new adapter module that implements the required mapping and discovery logic interfaces defined by the registry framework. This ensures the registry can evolve with the agent ecosystem.


??? note "5.5 Cross-Protocol Interoperability Limits"
    The registry primarily enables discovery and identity verification across protocols. An A2A agent can discover an agent advertising MCP tools, verify its identity via PKI, and potentially interact if it also understands MCP or uses a gateway. ANS does not automatically translate A2A tasks into MCP requests. It provides the foundational trust and location information, but deeper semantic interoperability often requires additional mechanisms or multi-protocol support within the agents themselves.


??? note "5.6 Protocol Adapter API Definition"
    Protocol Adapters are implemented as plugins that conform to the following interface (expressed in a language-agnostic way; adapt to your chosen implementation language): Important Considerations:

    - This is a basic interface. More complex scenarios might require additional methods (e.g., for handling updates, deletions, etc.).
    - The Map&lt;String, Object&gt; type should be replaced with more specific data structures based on your chosen implementation language and registry data model.
    - Error handling should be implemented using exceptions or appropriate return codes.
    - **SUMMARY OF ANS FUNCTIONAL LAYERS**
    - **ANS Component ANS Functional JSON Schema Implementation**
    - **Layer** — Policy Enforcement Request Forward-chaining rule processor with sequential evaluation Engine Processing of Agent's certs.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 32)](https://genai.owasp.org/download/47278/#page=32)</small>

### 6. Security Analysis and Considerations

??? note "6.1 MAESTRO-Based Threat Analysis"
    This section presents a systematic security threat analysis of the proposed ANS protocol.


??? note "6.1.1 Threat: Agent Impersonation"
    - **Risk** — An adversary attempts to impersonate a legitimate, registered agent inside the ecosystem.
    - **Mitigation Strategy** — Mandatory implementation of PKI. Verification of agent identity through validation of agent-specific digital certificates (Cert) issued by a trusted CA. Agent must prove possession of the private key.
    - Formal Check:
    - Agent MUST provide valid Cert on registration.
    - RA MUST verify Cert against trusted CA.
    - All communication MUST be digitally signed; recipient MUST verify signature using public key from Cert.
    - See Section 3.2 (PKI Integration) and 3.7 (Agent Identity).
    - **MAESTRO Layer Mapping** — Layer 7 (Agent Ecosystem) - Agent
    - Impersonation/Identity Attack.

??? note "6.1.2 Threat: Registry Poisoning"
    - **Risk** — An adversary tries to inject malicious data into the Agent Registry (e.g., corrupting agentCapabilities or Endpoints).
    - **Mitigation Strategy** — Strict RA validation during registration/renewal; cryptographic signing of registry responses (secure resolution); stringent database access controls. Secure resolution ensures responses are signed by the Agent Registry's private key, verifiable by clients.
    - Formal Check:
    - RA validation procedures (Section 3.1).
    - Secure, authenticated registry responses (Section 3.5.4 leveraging PKI Section 3.2).
    - Database access controls (Infrastructure L4 / Data L2).
    - MAESTRO Layer Mapping:
    - Layer 7 (Agent Ecosystem) - Compromised Agent Registry, Malicious Agent Discovery.
    - Layer 6 (Security and Compliance) - RA validation policies, cryptographic signing.
    - Layer 4 (Deployment and Infrastructure) / Layer 2 (Data Operations) - Database access controls.

??? note "6.1.3 Threat: Man-in-the-Middle (MitM) Attacks"
    - **Risk** — An adversary modifies communications between system components (agent-agent, agent-registry, agent-RA/CA).
    - **Mitigation Strategy** — Message authenticity/integrity via digital signatures (agent's PKI private key). Secure transport (e.g., mTLS) is best practice but PKI signing is the core mechanism discussed. Formal resolution algorithm (3.5.3) enforces response integrity.
    - **Formal Check** — PKI signing (Section 3.2).
    - MAESTRO Layer Mapping:
    - Layer 4 (Deployment and Infrastructure) - Targets communication channels. Secure transport operates here.
    - Layer 6 (Security and Compliance) - PKI framework providing keys/certs managed via L6.

??? note "6.1.4 Threat: Denial of Service (DoS) / Distributed Denial of Service (DDoS)"
    - **Risk** — Adversary attempts to incapacitate Agent Registry, RA, CA, or resolution services via traffic flooding or resource exhaustion.
    - **Mitigation Strategy** — Resilience through distributed implementation design. Standard operational defenses (rate limiting, DDoS protection services). Formal resolution algorithms may include DoS limits.
    - **Formal Check** — Architectural design (distributed options in Section 8).
    - MAESTRO Layer Mapping:
    - Layer 4 (Deployment and Infrastructure) - DoS attacks target L4 availability. Architectural resilience is L4 design.
    - Layer 7 (Agent Ecosystem) - Impact felt at L7 (disrupted discovery/interaction).

??? note "6.2 Additional Security Controls and Considerations"
    Implementing ANS requires thorough threat modeling and comprehensive security controls.


??? note "6.2.1 PKI Security Controls"
    - **Certificate Revocation** — Robust CRL or OCSP mechanisms are essential.
    - **Secure Key Storage** — Agent private keys must be protected (HSMs, secure enclaves, OS key stores). Compromise requires immediate revocation/re-issuance.
    - **Registry Access Control** — Strict authentication/authorization for registry management (RA) and potentially querying.
    - **RA Validation** — Rigorous process to prevent malicious registration (domain validation, organizational checks, manual review).

??? note "6.2.2 ANS-Specific Security Controls"
    - **Resolution Integrity** — Use DNSSEC-like mechanisms or signed responses to prevent ANS Manipulation/Spoofing.
    - **DoS Mitigation** — Standard defenses (rate limiting, firewalls, anycast) for resolution Endpoints.
    - **CA Security** — Standard CA best practices (offline roots, audits, HSMs) are mandatory. Consider using established, trusted CAs.
    - **Sybil Attack Resistance** — Registration processes should make creating fake identities difficult/costly.

??? note "6.2.3 Protocol Integration Security"
    - **Protocol-Specific Security** — Leverage security features within A2A, MCP, ACP (e.g., OAuth, capability tokens) for agent-to-agent communication post-discovery.
    - **Governance and Trust Framework** — Clear policies, liability, and trust anchors are essential for adoption.

??? note "6.2.4 Side-Channel Deanonymization and Mitigation"
    The process of querying the Agent Registry for specific agentCapabilities could unintentionally reveal sensitive information about the querier's intent, business objectives, or operational profile. To mitigate this risk, the implementation must prioritize:

    - **Private Information Retrieval (PIR) implementation** — To enable retrieval of information from the Agent Registry without revealing which information is being retrieved. Evaluate various PIR libraries to determine the most secure and efficient implementation based on use case. Prioritize the most performant and secure library.
    - **Anonymized Query Relays** — Implementing query relays to hide the origin of the requests and prevent ANS Registry from seeing what agents are querying for what capabilities.
    - **Differential Privacy for Aggregated Query Data** — Anonymize all data before sending to a 3rd party, ensuring that PII isn't included in the request.
    - **Query Pattern Analysis** — Analyzing query patterns for anomalous behavior, and block queries that look suspicious.
    - **Rate Limiting** — Implementing rate limiting to prevent potential DDOS attacks, and help obfuscate queries.
    - **Auditing** — Ensure all security implementations are audited regularly.
    - **Privacy Controls for Query and Response Data** — Implementation of data anonymization techniques to enhance privacy compliance.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 36)](https://genai.owasp.org/download/47278/#page=36)</small>

### 7. Implementation Considerations

The Agent Registry can be implemented using various patterns: The Agent Registry can be implemented using various patterns. The choice depends on scale, trust model, performance requirements, administrative overhead, and cost. The Protocol Adapter Layer suits a plugin architecture. Below is a decision matrix to help guide the selection:

- **Centralized** — Simple management, but single point of failure/bottleneck. Suitable for smaller/private deployments.
- **Distributed** — Offers resilience and scalability. Options:
- **Distributed Hash Table (DHT)** — Scalable P2P lookup, complex state management.
- **Distributed Database** — Technologies like Cassandra, CockroachDB (strong/eventual consistency). Requires coordination (Paxos, Raft).
- **Blockchain/DLT** — Smart contracts as Registry Agent, transactions validated/recorded on-chain.
- **Federated** — Independent registries interoperate (organizational/geographic boundaries). Requires inter-registry protocols and trust. To enable seamless cross-registry discovery and interaction, federated registries require standardized mechanisms for verifying agent identities and resolving ANSNames across domains.
- **Hybrid** — Combines elements (e.g., centralized RA/CA, distributed/replicated read nodes). Caching layers (Redis, Memcached) improve performance. Requires careful consistency management.

??? note "Decision Matrix: — Feature Centralized Distributed Distributed Blockchain/DLT Federated (Cassandra) (DHT)"
    Consistency Strong Tunable Eventual Strong Tunable (Eventual) (Eventual) Latency Low Medium Medium to High Medium to High High

    - **Tolerance** — Security Medium Medium Medium High Medium
    - **Cost** — Complexity Low Medium High High Medium
    - **Implementation Patterns:**
    - **Centralized** — Simple management, but a single point of failure and a potential bottleneck. Suitable for smaller or private deployments.
    - **Distributed (Cassandra, CockroachDB)** — Offers resilience and scalability. Technologies like Cassandra provide tunable consistency (eventual). Requires coordination mechanisms.
    - **Distributed (DHT)** — Scalable P2P lookup, complex state management. Suitable for very large-scale deployments with relaxed consistency requirements.
    - **Blockchain/DLT** — Smart contracts as Registry Agents, transactions validated and recorded on-chain. Offers high security and auditability but suffers from high latency, limited scalability, and significant write amplification.
    - **Federated** — Independent registries interoperate (organizational or geographic boundaries). Requires inter-registry protocols and trust management.
    - **Hybrid** — Combines elements (e.g., centralized RA/CA, distributed/replicated read nodes). Caching layers (Redis, Memcached) improve performance. Requires careful consistency management.
    - **Key Considerations:**
    - **Consistency vs. Latency** — Strong consistency (e.g., in a centralized system) means that all reads see the most recent write, but it can increase latency. Eventual consistency (e.g., in Cassandra or a DHT) allows for lower latency and higher scalability, but reads may not always reflect the most recent write.
    - **Write Amplification (Blockchain)** — Be aware of the significant write amplification in blockchain solutions. This can lead to high storage costs and performance bottlenecks.
    - **Operational Cost** — Consider the operational cost of each pattern, including hardware, software, and personnel costs. Blockchain solutions, in particular, can be expensive to operate due to the need for specialized hardware and expertise.
    - **Complexity** — Distributed systems, especially those based on DHTs or blockchains, are more complex to design, implement, and maintain than centralized systems.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 40)](https://genai.owasp.org/download/47278/#page=40)</small>

### 8. Future Considerations

This proposal lays the groundwork; future work should explore:

- **Prototype Implementation** — Build and evaluate a working ANS prototype (See GitHub: <https://github.com/kenhuangus/dns-for-agents/>).
- Explore an innovative bootstrap model for distributed trust infrastructure, focusing on a foundation-led root governance approach with delegated sub-spaces (similar to Cloud Native Computing Foundation certificate transparency roots), alongside a comprehensive funding and fee schedule that creates a sustainable, flexible ecosystem for trust delegation and verification across different organizational scales and…
- **Performance & Scalability** — Benchmark resolution latency, registration throughput, and scalability under load.
- **Advanced Cryptography** — Investigate privacy-preserving techniques (e.g., zero-knowledge proofs) for capability advertisement/selective disclosure.
- **Formal Verification** — Mathematically model and verify security properties of registration/resolution protocols.
- **Detailed Governance Model** — Develop comprehensive policies for naming, CA/RA operations, disputes, and trust framework evolution.
- **Platform Integration** — Demonstrate integration with agent frameworks (LangChain, AutoGen, CrewAI) and cloud platforms.
- **Semantic Interoperability** — Research mechanisms leveraging ANS metadata for deeper cross-protocol communication (standardized capability ontologies, translation gateways).
- **Reputation Systems** — Integrate reputation scores/endorsements to enhance trust.
- **ANS agentCapability Negotiation and Binding Protocol** — Develop standardized protocols for agents to negotiate capabilities post-resolution (capability mapping taxonomies, binding, and quality of service).
- Draft a governance white-paper detailing name allocation, fee model, dispute arbitration, and root CA stewardship.

??? note "9. Conclusion"
    ANS offers a foundational infrastructure for a more secure, trustworthy, and interconnected agentic AI ecosystem. Its broad impact includes: The modular Protocol Adapter Layer ensures extensibility. ANS provides foundational trust and discovery, enabling agents on different standards to find and securely contact each other. While challenges remain (governance, scalability, semantic interoperability), ANS is a necessary step towards a robust agentic AI ecosystem.

    - **Enhancing Interoperability** — Protocol-agnostic directory facilitates seamless communication between diverse agents.
    - **Boosting Trust and Security** — PKI integration enhances trust for sensitive domains (finance, healthcare, cybersecurity).
    - **Accelerating Innovation** — Lowers barriers by providing common discovery/identity, letting developers focus on agent solutions.
    - **Facilitating Autonomous Systems** — Critical enabler for systems needing dynamic, secure discovery and interaction (autonomous vehicles, smart cities).
    - **Powering Secure AI Marketplaces** — Foundation for marketplaces with verifiable agent identities/capabilities.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 43)](https://genai.owasp.org/download/47278/#page=43)</small>

### Appendix A: Complete Request/Response Schemas

The detailed JSON Schema documents for registry interactions are maintained externally. Please ensure these schemas are well-commented and validated in any implementation.

- **AgentRegistrationRequest Schema** — <https://github.com/kenhuangus/dns-for-agents/blob/main/agent_registration_request_schema.json>
- **AgentRenewalRequest Schema** — <https://github.com/kenhuangus/dns-for-agents/blob/main/agent_renewal_request_schema.json>
- **AgentRegistrationResponse Schema** — <https://github.com/kenhuangus/dns-for-agents/blob/main/agent_registration_response_schema.json>
- **AgentRenewalResponse Schema** — <https://github.com/kenhuangus/dns-for-agents/blob/main/agent_renewal_response_schema.json>
- **AgentCapabilityRequest Schema** — <https://github.com/kenhuangus/dns-for-agents/blob/main/agent_capability_request.schema.json>
- **AgentCapabilityResponse Schema** — <https://github.com/kenhuangus/dns-for-agents/blob/main/agent_capability_response.schema.json>

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 50)](https://genai.owasp.org/download/47278/#page=50)</small>

### Appendix B: Glossary of Terms Agent Name Service (ANS)

- **A2A (Agent2Agent Protocol)** — A communication protocol developed by Google Cloud for standardizing inter-agent communication, designed to bridge different agent frameworks.
- **ACP (Agent Communication Protocol)** — A protocol designed by IBM Research to standardize how agents communicate, enabling automation, collaboration, UI integration, and developer tooling.
- **Agent** — An autonomous software entity capable of performing tasks, making decisions, and interacting with other agents or systems.
- **Agent Identity** — The verifiable identity of an agent within the ANS ecosystem, comprising cryptographic identity (PKI certificate), logical identity (ANSName), and protocol-specific identities.
- **Agent Registry** — A database storing registered agent information including capabilities, security policies, PKI certificates, protocol-specific metadata, and registration/renewal timestamps.
- **agentCapability** — A specific function, service, or skill that an agent can perform or provide to other agents or users.
- **ANS (Agent Name Service)** — A universal directory service framework that enables secure discovery and interoperability between AI agents across different protocols and platforms.
- **ANSName** — A structured identifier for agents in the ANS ecosystem, following the format: Protocol://AgentID.agentCapability.Provider.vVersion.Extension.
- **CA (Certificate Authority)** — A trusted entity that issues and manages digital certificates that bind public keys to entities (like agents) to establish a chain of trust in the ANS ecosystem.
- **Certificate Chain Verification** — The process of validating a certificate by checking the chain of trust from the certificate up to a trusted root certificate authority.
- **Certificate Revocation** — The process of invalidating a certificate before its expiration date, typically due to a key compromise or when an agent is deregistered.
- **Certificate Revocation List (CRL)** — A list of digital certificates that have been revoked before their scheduled expiration date and should no longer be trusted.
- **CRL (Certificate Revocation List)** — A mechanism used to check if a certificate has been revoked and is no longer valid.
- **CSR (Certificate Signing Request)** — A message sent by an agent to a Certificate Authority to apply for a digital certificate.
- **Digital Signature** — A mathematical scheme for verifying the authenticity and integrity of digital messages or documents.
- **Distributed Hash Table (DHT)** — A decentralized distributed system that provides a lookup service similar to a hash table, used as one possible implementation strategy for the Agent Registry.

<small>:material-file-document-outline: [Read this chapter in the PDF (p. 51)](https://genai.owasp.org/download/47278/#page=51)</small>

!!! quote "Source"
    Extracted from **[Agent Name Service (ANS) for Secure AI Agent Discovery v1.0](https://genai.owasp.org/resource/agent-name-service-ans-for-secure-al-agent-discovery-v1-0/)** ([PDF](https://genai.owasp.org/download/47278/)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
