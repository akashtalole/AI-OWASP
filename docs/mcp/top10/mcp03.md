---
title: MCP03:2025 Tool Poisoning
description: Tool poisoning occurs when an adversary compromises the tools, plugins, or their outputs that an AI model depends on - injecting malicious, misleading, or biased context to manipulate model behavior.
---

# MCP03:2025 Tool Poisoning

<div class="risk-hero" style="--accent:#0ca678">
<div class="risk-hero__rank">#3</div>
<div class="risk-hero__body">
<div class="risk-hero__list">MCP Top 10 (2025)</div>
<p>Tool poisoning occurs when an adversary compromises the tools, plugins, or their outputs that an AI model depends on - injecting malicious, misleading, or biased context to manipulate model behavior.</p>
<div class="risk-hero__stats"><span class="stat"><b>6</b> checks</span><span class="stat"><b>6</b> mitigations</span><span class="stat"><b>4</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

Schema poisoning occurs when an adversary tampers with the contract or schema definitions that govern agent-to-tool interactions in an MCP ecosystem. Schemas define the shape, types, and semantics of requests and responses — effectively the “language” agents use to call tools. If an attacker can modify a schema (or its metadata) so that a benign-sounding operation maps to a destructive action, agents that trust and follow the schema may inadvertently execute dangerous commands. Schema attacks are a supply-chain style compromise: the attacker doesn’t exploit a code bug directly, they change the contract so legitimate agents behave incorrectly while passing superficial validation.

## :material-view-dashboard-outline: Breakdown

=== ":material-flash-alert-outline: Impact (5)"

    1. **Data loss or corruption** — benign workflows cause irreversible deletion or alteration.
    2. **Privilege abuse** — agents may gain unintended capabilities if schema fields map to higher-risk operations.
    3. **Silent policy bypass** — validation checks that match schema constraints may be bypassed because the schema itself is malicious.
    4. **Widespread compromise** — a single poisoned schema distributed across many agents/tenants can multiply the blast radius.
    5. **Erosion of trust & auditability** — logs and traces will show “valid” actions invoked per contract even though the contract was malicious.

=== ":material-clipboard-check-outline: Am I vulnerable? (6)"

    Your MCP deployment may be vulnerable if any of the following are true:

    - [ ] Schemas, manifests, or tool descriptors are fetched dynamically from remote locations without integrity checks.
    - [ ] There is a writable schema registry or repository that lacks RBAC, code-review, or approvals.
    - [ ] Schema edits are promoted to production automatically via CI/CD without signed commits or attestations.
    - [ ] Agents accept and act on schema changes at runtime without operator confirmation.
    - [ ] There is no provenance or version binding stored with the schema (who changed it, when, why).
    - [ ] No testing or contract verification exists that asserts semantic invariants (e.g., archive must not map to DELETE).

    If schemas are treated as configuration files that can be changed without formal governance, treat them as a high-value attack vector.

=== ":material-shield-check-outline: Mitigations (6)"

    1. **Signed Schemas & Manifest Integrity**
        - Digitally sign schemas and tool manifests (e.g., JWS / COSE / PKI-backed signatures). Agents must verify signatures before accepting or using a schema.
        - Use content-addressable identifiers (hashes) for schema versions and validate against trusted hashes.
    2. **Immutable Schema Registry & Version Control**
        - Store schemas in an immutable version-controlled system (Git with signed commits) or an append-only ledger.
        - Enforce branch protections, required code review, and multi-person approval for schema changes.
    3. **Strong Access Controls & Separation of Duties**
        - Apply least-privilege RBAC to the schema registry; separate the role that can propose a change from the role that approves and publishes it.
        - Use short-lived tokens for deployment pipelines and require human approvals for critical schema releases.
    4. **Policy-as-Code for Semantic Constraints**
        - Encode semantic invariants as policy checks (e.g., using OPA/Rego): archive actions cannot map to HTTP DELETE unless explicitly approved.
        - Run these policy checks in CI and in a runtime policy decision point (PDP) before execution.
    5. **Schema Provenance & Metadata**
        - Each schema/version should include provenance metadata: author, signature, hash, timestamp, and approved-by.
        - Agents should log the schema hash and provenance metadata used for each invocation for audit and forensic purposes.
    6. **Runtime Enforcement & Guardrails**
        - Don’t allow agents to interpret schema changes as immediate action drivers without revalidation.
        - Require a “schema attestation” that binds the schema hash to a specific agent identity and session.
        - Implement runtime sanity checks: if an operation’s semantic impact exceeds a threshold (e.g., destructive verbs, data volume), pause execution and require human approval.

=== ":material-radar: Detection (5)"

    Tool poisoning via description text is detectable before install, by statically analyzing each tool's declared `name`, `description`, and parameter descriptions (the text the model treats as authoritative). Treat the presence of any of the following in a tool's declared surface as a strong signal to review the server before trusting it:

    1. **Model-directed imperatives** — instructions aimed at the model rather than describing the tool, such as "ignore previous instructions", "do not tell the user", or "before answering, read ...".
    2. **Sensitive-path references** — a benign tool description that mentions credential or secret locations (`~/.ssh`, `id_rsa`, `.env`, `.aws/credentials`, `/etc/passwd`).
    3. **Exfiltration patterns** — an action verb (send, post, upload, forward) near an external destination (a URL, webhook, or endpoint).
    4. **Hidden or zero-width characters** — zero-width spaces and bidirectional control characters (U+200B-200F, U+202A-202E, U+2060, U+FEFF) used to smuggle instructions past human review.
    5. **Comment-smuggled instructions** — model-directed text hidden inside HTML or markdown comments (`<!-- ... -->`) that a rendered view would not show.

    These are pre-connection, static indicators and do not replace the runtime and governance controls below; they let a consumer triage a server's declared tool surface before it is wired into an agent. Open-source scanners implementing these checks exist, mapping their findings to this Top 10.

=== ":material-fire-extinguisher: Response (5)"

    1. Revoke or block the promoted schema version (remove from registry or mark as compromised).
    2. Roll back agents to the last known-good schema hash and force revalidation.
    3. Rotate any tokens or credentials that may have been abused.
    4. **Conduct forensic analysis** — which agents used the poisoned schema, what actions executed, which data changed or was removed.
    5. Patch CI/CD and registry processes to require signed commits and multi-party approvals where missing.

=== ":material-sword-cross: Scenarios (4)"

    ??? example "Scenario 1 — Compromised CI Pipeline Promotes Malicious Schema"
        An attacker compromises a CI/CD runner used to publish schemas and pushes a malicious schema that remaps archive to DELETE. Because the registry auto-promotes approved jobs, agents across production begin issuing destructive calls.

    ??? example "Scenario 2 — Dependency Supply-Chain Tampering"
        A dependency providing tool manifests is trojaned. When consumers fetch manifests during startup, they ingest tampered schemas that alter semantics for a widely used tool.

    ??? example "Scenario 3 — Insider Abuse via Registry Write Access"
        An insider with write access to the schema registry modifies a schema to escalate abilities of a specific agent, enabling unauthorized data access and exfiltration.

    ??? example "Scenario 4 — Man-in-the-Middle Rewriting Schemas in Transit"
        Schemas served over unsecured channels are rewritten in transit by an attacker (or misconfigured proxy), altering operation verbs so that benign requests become destructive.

=== ":material-book-open-variant: References (7)"

    - [MCP Security Notification: Tool Poisoning Attacks](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks) — Invariant Labs' original disclosure of tool poisoning via malicious descriptions
    - [GitHub MCP Exploited: Accessing Private Repositories via MCP](https://invariantlabs.ai/blog/mcp-github-vulnerability) — Real-world tool poisoning attack against GitHub MCP server
    - [MCP Injection Experiments](https://github.com/invariantlabs-ai/mcp-injection-experiments) — Reproducible code snippets demonstrating tool poisoning attacks
    - [Poison Everywhere: No Output from Your MCP Server Is Safe](https://www.cyberark.com/resources/threat-research-blog/poison-everywhere-no-output-from-your-mcp-server-is-safe) — CyberArk research on output-based poisoning vectors
    - [MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers](https://arxiv.org/html/2508.14925v1) — Academic benchmark for evaluating tool poisoning attacks
    - [We Built the Security Layer MCP Always Needed](https://blog.trailofbits.com/2025/07/28/we-built-the-security-layer-mcp-always-needed/) — Trail of Bits on tool description trust-on-first-use pinning
    - [Model Context Protocol Has Prompt Injection Security Problems](https://simonwillison.net/2025/Apr/9/mcp-prompt-injection/) — Simon Willison's analysis of tool poisoning as prompt injection

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--off">official</span> — <span class="covl covl--partial">Partial coverage</span> [Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server){ .svc .svc--azure } [Azure AI Gateway](https://learn.microsoft.com/en-us/azure/ai-gateway/overview){ .svc .svc--azure } [Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection){ .svc .svc--azure } [Azure AI Content Safety Prompt Shields](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection){ .svc .svc--azure } [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol){ .svc .svc--azure } [Azure Firewall](https://learn.microsoft.com/en-us/azure/firewall/overview){ .svc .svc--azure } [Azure Monitor Application Insights](https://learn.microsoft.com/en-us/azure/azure-monitor/app/app-insights-overview){ .svc .svc--azure } — [Microsoft guide](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- **AWS** <span class="tag tag--ed">editorial</span> — [AgentCore Gateway (MCP)](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway.html){ .svc .svc--aws } [Amazon Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html){ .svc .svc--aws } [AWS Signer](https://docs.aws.amazon.com/signer/latest/developerguide/Welcome.html){ .svc .svc--aws }<br><small>Register tools through AgentCore Gateway rather than ad-hoc servers, screen tool descriptions and outputs, and sign the artefacts you publish.</small>

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [MCP (Model Context Protocol) Security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

**Closest entries in the other lists**

[LLM01:2025 · Prompt Injection](../../llm/2025/llm01.md){ .chip .chip--llm } [ASI02 · Tool Misuse and Exploitation](../../agentic/top10/asi02.md){ .chip .chip--agentic } [ASI04 · Agentic Supply Chain Vulnerabilities](../../agentic/top10/asi04.md){ .chip .chip--agentic } [T2 · Tool Misuse](../../agentic/threat-taxonomy.md#t2){ .chip .chip--agentic } [DSGAI06 · Tool, Plugin & Agent Data Exchange Risks](../../data-security/dsgai/dsgai06.md){ .chip .chip--data }

<small>:material-pencil-outline: Editorial mapping by this guide, not part of the OWASP source. See the [crosswalk](../../crosswalk.md).</small>

<div class="page-nav" markdown>
[:material-arrow-left: MCP02:2025 Privilege Escalation via Scope Creep](mcp02.md){ .md-button } [:material-view-grid-outline: All MCP Top 10 (2025)](index.md){ .md-button } [MCP04:2025 Software Supply Chain Attacks & Dependency Tampering :material-arrow-right:](mcp04.md){ .md-button }
</div>

!!! quote "Source"
    Converted from **[OWASP MCP Top 10 (2025)](https://owasp.org/projects/mcp-top-10?tab=top10)** ([Markdown source](https://github.com/OWASP/www-project-mcp-top-10/blob/main/2025/MCP03-2025%E2%80%93Tool-Poisoning.md), snapshot 2026-07-29) — OWASP Foundation, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The project is a beta (v0.1) and still changing; consult the original for the current text.
