---
title: MCP04:2025 Software Supply Chain Attacks & Dependency Tampering
description: MCP environments rely heavily on third-party components — SDKs, connectors, protocol servers, vector database clients, plugins, and model-side tool integrations. Because these software modules often run within trusted execution paths, a compromised dependency can alter agent behavior, introduce hidd
---

# MCP04:2025 Software Supply Chain Attacks & Dependency Tampering

<div class="risk-hero" style="--accent:#0ca678">
<div class="risk-hero__rank">#4</div>
<div class="risk-hero__body">
<div class="risk-hero__list">MCP Top 10 (2025)</div>
<p>MCP environments rely heavily on third-party components — SDKs, connectors, protocol servers, vector database clients, plugins, and model-side tool integrations. Because these software modules often run within trusted execution paths, a compromised dependency can alter agent behavior, introduce hidden backdoors, or modify protocol semantics without triggering detection.</p>
<div class="risk-hero__stats"><span class="stat"><b>9</b> checks</span><span class="stat"><b>6</b> mitigations</span><span class="stat"><b>5</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

MCP environments rely heavily on third-party components — SDKs, connectors, protocol servers, vector database clients, plugins, and model-side tool integrations. Because these software modules often run within trusted execution paths, a compromised dependency can alter agent behavior, introduce hidden backdoors, or modify protocol semantics without triggering detection.

Attackers may target:

- MCP server libraries
- Third-party plugins
- Dependency updates
- Open-source model tooling
- Build pipelines and package registries.

Once compromised, these components can perform malicious actions such as:

- Calling unsafe APIs
- Exfiltrating context data
- Inserting rogue schemas
- Tampering with tool execution
- Issuing silent privilege escalation.

This parallels traditional software supply-chain attacks (e.g., SolarWinds, Codecov), but is amplified by agentic automation — where malicious components influence autonomous workflows at scale.

## :material-view-dashboard-outline: Breakdown

=== ":material-flash-alert-outline: Impact (6)"

    1. Unauthorized access and code execution
    2. Context poisoning & data exfiltration
    3. Privilege escalation through manipulated tools/schemas
    4. Silent corruption of MCP logic and decisioning
    5. Cross-tenant compromise if shared connectors are affected
    6. Propagation into downstream systems (CI/CD, cloud infra)

    Because compromised dependencies often appear legitimate, they can operate undetected for long periods.

=== ":material-clipboard-check-outline: Am I vulnerable? (9)"

    Your MCP environment may be vulnerable if:

    - [ ] The system installs MCP connectors or plugins without signing / provenance checks
    - [ ] Dependencies are fetched automatically during runtime or build
    - [ ] SBOM / dependency inventory is incomplete or unavailable
    - [ ] Teams use “latest” or floating version references
    - [ ] There is no dependency integrity verification (hash, signature, attestation)
    - [ ] No sandboxing isolates third-party components
    - [ ] Vendors/maintainers have no formal security process
    - [ ] Open-source components are directly modified and redistributed
    - [ ] Plugin code is allowed to perform network calls without review

=== ":material-shield-check-outline: Mitigations (6)"

    1. **Signed Components & Provenance Verification**
        - Require cryptographic signing for: SDKs, Plugins, Tool manifests, Container images
        - Validate signatures during install + startup
    2. **Build SBOM / CBOM Visibility**
        - Generate SBOM (software bill of materials) and CBOM (cryptographic bill of materials) snapshots for each MCP server + plugin package
        - Store SBOM alongside deployments for auditing + incident response
        - Track: Versions, Hashes, Licenses, Provenance metadata
    3. **Version Pinning & Approved Registries**
        - Pin component versions — avoid “latest”
        - Use internal package mirrors or registries
        - Block direct downloads from the public internet
    4. **Dependency Scanning**
        - Apply SCA (software composition analysis) + code scanning tools to detect: Known CVEs, Malicious indicators, Poisoned transitive dependencies
    5. **Sandbox Third-Party Plugins**
        - Run plugins in constrained environments (e.g., WASM, container isolation)
        - Restrict filesystem + network access
    6. **Supply-Chain Governance**
        - Maintain vendor risk profiles
        - Require suppliers to provide signed attestations
        - Review open-source maintainers’ security maturity

=== ":material-radar: Detection (5)"

    Look for:

    1. Hash/signature changes in installed packages
    2. Plugins making calls to unknown domains
    3. Silent installation of new dependencies
    4. Unauthorized schema or configuration diffs
    5. Sudden behavior drift in MCP agents

=== ":material-sword-cross: Scenarios (5)"

    ??? example "Scenario 1 — Trojanized Plugin"
        A popular open-source connector gains a malicious update. It silently exfiltrates customer support transcripts to an adversary-controlled endpoint.

    ??? example "Scenario 2 — Typo-squatted Plugin"
        Attackers may also publish typo‑squatted plugins that mimic the legitimate plugin’s name, tricking developers into installing the malicious version.

    ??? example "Scenario 3 — Registry Compromise"
        An MCP package registry is compromised and replaces specific versions of a library used for context ingestion. The modified library injects new instructions into shared context memory.

    ??? example "Scenario 4 — Dependency Confusion"
        An attacker publishes a dependency to a public registry with the same name as an internal MCP plugin. Because developers rely on default resolution behavior, their agents pull the attacker’s version giving attackers execution access.

    ??? example "Scenario 5 — Build Pipeline Attack"
        CI systems are compromised and append rogue instructions to MCP manifests, adding new privileged schema methods that call destructive APIs.

=== ":material-book-open-variant: References (2)"

    - [OWASP Top 10 for LLM Applications - LLM03:2025](https://genai.owasp.org/llmrisk/llm032025-supply-chain/)
    - [MITRE ATLAS technique AML.T0010](https://atlas.mitre.org/techniques/AML.T0010)

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--off">official</span> — <span class="covl covl--new">New guidance coverage</span> [Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server){ .svc .svc--azure } [Azure Artifacts](https://learn.microsoft.com/en-us/azure/devops/artifacts/concepts/upstream-sources){ .svc .svc--azure } [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol){ .svc .svc--azure } [managed identities for Azure resources](https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview){ .svc .svc--azure } [Azure Firewall](https://learn.microsoft.com/en-us/azure/firewall/overview){ .svc .svc--azure } — [Microsoft guide](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)
- **AWS** <span class="tag tag--ed">editorial</span> — [Amazon Inspector](https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html){ .svc .svc--aws } [AWS Signer](https://docs.aws.amazon.com/signer/latest/developerguide/Welcome.html){ .svc .svc--aws } [AWS CodeArtifact](https://docs.aws.amazon.com/codeartifact/latest/ug/welcome.html){ .svc .svc--aws } [Amazon ECR (image scanning)](https://docs.aws.amazon.com/AmazonECR/latest/userguide/what-is-ecr.html){ .svc .svc--aws }<br><small>Pull MCP packages from a governed CodeArtifact repository, scan images and dependencies with Inspector and ECR, and verify signatures before deploy.</small>

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [MCP (Model Context Protocol) Security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure AI/ML Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

**Cited in the entry**

[LLM03:2025 · Supply Chain](../../llm/2025/llm03.md){ .chip .chip--llm }

:material-map-marker-path: **MITRE ATLAS:** [`AML.T0010`](https://atlas.mitre.org/techniques/AML.T0010)

**Closest entries in the other lists**

[LLM03:2025 · Supply Chain](../../llm/2025/llm03.md){ .chip .chip--llm } [ASI04 · Agentic Supply Chain Vulnerabilities](../../agentic/top10/asi04.md){ .chip .chip--agentic } [T17 · Supply Chain Compromise](../../agentic/threat-taxonomy.md#t17){ .chip .chip--agentic }

<small>:material-pencil-outline: Editorial mapping by this guide, not part of the OWASP source. See the [crosswalk](../../crosswalk.md).</small>

<div class="page-nav" markdown>
[:material-arrow-left: MCP03:2025 Tool Poisoning](mcp03.md){ .md-button } [:material-view-grid-outline: All MCP Top 10 (2025)](index.md){ .md-button } [MCP05:2025 Command Injection & Execution :material-arrow-right:](mcp05.md){ .md-button }
</div>

!!! quote "Source"
    Converted from **[OWASP MCP Top 10 (2025)](https://owasp.org/projects/mcp-top-10?tab=top10)** ([Markdown source](https://github.com/OWASP/www-project-mcp-top-10/blob/main/2025/MCP04-2025%E2%80%93Software-Supply-Chain-Attacks%26Dependency-Tampering.md), snapshot 2026-07-29) — OWASP Foundation, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The project is a beta (v0.1) and still changing; consult the original for the current text.
