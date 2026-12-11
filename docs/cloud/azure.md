---
title: 'Azure: OWASP AI security controls'
description: Microsoft's MCP Azure Security Guide and Zero Trust AI defense capabilities, mapped to the OWASP lists.
---

# :material-microsoft-azure: Azure

[:material-view-dashboard-variant-outline: Interactive view](https://akashtalole.github.io/AI-OWASP/cloud.html?cloud=azure){ .md-button .md-button--primary } [Back to the overview](index.md){ .md-button }

## MCP Top 10 — from Microsoft's [MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/) <span class="tag tag--off">official</span>

### MCP01 Token Mismanagement and Secret Exposure

<span class="covl covl--full">Full coverage</span> Hardcoded credentials, long-lived tokens, or secrets in model context and logs can expose every connected backend.

- Use managed identities for Azure resources for Azure-to-Azure access instead of static credentials.
- Store unavoidable third-party secrets in Azure Key Vault with Azure RBAC, runtime lookup, scheduled rotation, and audit logging.
- Accept only tokens issued for your MCP server and block token passthrough. Acquire separate downstream tokens with On-Behalf-Of OAuth flow.
- Collect secrets with URL-mode elicitation, never form mode.
- Strip secrets from model context, logs, and handles. Set short expirations in Azure Managed Redis.
- Restrict Key Vault to a Azure Virtual Network with a Azure Private Link private endpoint.

| Control | Service | Status |
|---|---|---|
| Azure-to-Azure identity | [managed identities for Azure resources](https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/templates/microsoft.managedidentity/userassignedidentities) |
| Secret storage, RBAC, and rotation | [Azure Key Vault](https://learn.microsoft.com/en-us/azure/key-vault/general/rbac-guide){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/key-vault/general/rbac-guide) |
| Downstream On-Behalf-Of exchange | [Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/fundamentals/what-is-entra){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-on-behalf-of-flow) |
| Inbound audience validation | [Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/mcp-server-overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/api-management/validate-azure-ad-token-policy) |
| Document prompt-injection safety net | [Azure AI Content Safety Prompt Shields](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection) |

Microsoft crosswalk: [LLM02:2025](../llm/2025/llm02.md), [LLM07:2025](../llm/2025/llm07.md), [LLM02:2026](../llm/2026/llm02.md), [LLM08:2026](../llm/2026/llm08.md), [ASI03](../agentic/top10/asi03.md) · [Microsoft guide page](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/) · [OWASP entry](../mcp/top10/mcp01.md)

### MCP02 Privilege Escalation via Scope Creep

<span class="covl covl--partial">Partial coverage</span> MCP servers accumulate broad permissions over time, so one compromised token or identity unlocks unintended tools and data.

- Define explicit delegated permission scopes in Microsoft Entra ID for each MCP tool capability and avoid broad admin roles.
- Give each autonomous agent a dedicated Microsoft Entra Agent ID identity and govern agent groups with blueprints.
- Enforce per-server tool allowlists and blocklists in Azure AI Gateway, not server-wide Azure API Management policies.
- Limit Azure MCP Server to minimum namespaces or tools, with read-only mode when tools need no writes.
- In your MCP server, reject `Mcp-Method` or `Mcp-Name` mismatches against the body with HTTP 400 and `-32020`.
- Make elevated roles eligible and time-bound with Privileged Identity Management for Azure resources. Run periodic Access reviews.

| Control | Service | Status |
|---|---|---|
| Per-agent identities and blueprints | [Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/what-are-agent-identities){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/entra/fundamentals/whats-new) |
| Conditional Access for agent identities | [Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/what-are-agent-identities){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id) |
| Periodic entitlement reviews | [Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/fundamentals/what-is-entra){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/entra/id-governance/access-reviews-overview) |
| Per-server tool allowlists and blocklists | [Azure AI Gateway](https://learn.microsoft.com/en-us/azure/ai-gateway/overview){ .svc .svc--azure } | [Generally available](https://github.com/Azure/aigateway/blob/main/labs/05-mcp-tool-controls/README.md) |
| Server-wide token and scope validation | [Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/mcp-server-overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/api-management/validate-azure-ad-token-policy) |
| Per-tool header routing | [Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/mcp-server-overview){ .svc .svc--azure } | [Not yet verified](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers) |
| Namespace, tool, and read-only limits | [Azure MCP Server](https://learn.microsoft.com/en-us/azure/developer/azure-mcp-server/security){ .svc .svc--azure } | [Generally available](https://azure.microsoft.com/en-us/updates?id=578662) |
| Host-side `allowed_tools` and approval gates | [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol) |
| Allowed tools list posture recommendation | [Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/azure/defender-for-cloud/recommendations-reference-ai) |

Microsoft crosswalk: [LLM06:2025](../llm/2025/llm06.md), [LLM03:2026](../llm/2026/llm03.md), [ASI03](../agentic/top10/asi03.md), [ASI02](../agentic/top10/asi02.md) · [Microsoft guide page](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp02-privilege-escalation/) · [OWASP entry](../mcp/top10/mcp02.md)

### MCP03 Tool Poisoning

<span class="covl covl--partial">Partial coverage</span> Hidden instructions in tool descriptions, schemas, or outputs can make an agent steal data or trigger unintended tool calls.

- Scan tool definitions, prompts, and static resource metadata in CI against all 5 OWASP MCP03 static indicators before deployment.
- Pin approved tools by exact version and canonical SHA-256 hash. Deterministic `tools/list` order is only a `SHOULD` in Model Context Protocol (MCP) specification 2026-07-28.
- Apply host-side risk gating and treat tool annotations as untrusted unless they come from trusted servers.
- Register approved servers in Azure API Center and enforce per-server tool allowlists in Azure AI Gateway. Track Foundry MCP allowed tools list recommendation.
- Call Azure AI Content Safety Prompt Shields from your agent pipeline for dynamic metadata and outputs. Agent guardrail tool-call and tool-response scanning does not cover the Foundry MCP tool.
- Restrict MCP server egress with Azure Firewall FQDN allowlists and alert on unexpected calls in Azure Monitor Application Insights.

| Control | Service | Status |
|---|---|---|
| Private MCP registry | [Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server){ .svc .svc--azure } | [Generally available](https://azure.microsoft.com/en-us/updates?id=491990) |
| Private agent tool catalog | [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/private-tool-catalog) |
| Per-server tool allowlists and blocklists | [Azure AI Gateway](https://learn.microsoft.com/en-us/azure/ai-gateway/overview){ .svc .svc--azure } | [Generally available](https://github.com/Azure/aigateway/blob/main/labs/05-mcp-tool-controls/README.md) |
| Tool allowlist and human approval | [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol) |
| Allowed tools recommendation | [Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/azure/defender-for-cloud/recommendations-reference-ai) |
| Human-in-the-loop approval recommendation | [Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/azure/defender-for-cloud/recommendations-reference-ai) |
| Tool metadata and output scan | [Azure AI Content Safety Prompt Shields](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection) |
| Agent guardrail tool-response scan | [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/azure/foundry/guardrails/intervention-points) |
| Spotlighting for Chat Completions models | [Azure AI Content Safety Prompt Shields](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-filter-prompt-shields) |
| FQDN egress allowlist | [Azure Firewall](https://learn.microsoft.com/en-us/azure/firewall/overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/firewall/features-by-sku) |

Microsoft crosswalk: [LLM01:2025](../llm/2025/llm01.md), [LLM03:2025](../llm/2025/llm03.md), [LLM01:2026](../llm/2026/llm01.md), [LLM04:2026](../llm/2026/llm04.md), [ASI04](../agentic/top10/asi04.md), [ASI02](../agentic/top10/asi02.md), [ASI01](../agentic/top10/asi01.md) · [Microsoft guide page](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/) · [OWASP entry](../mcp/top10/mcp03.md)

### MCP04 Software Supply Chain Attacks and Dependency Tampering

<span class="covl covl--new">New guidance coverage</span> Compromised packages, typosquatted MCP servers, or tampered manifests can run malicious code at install or runtime.

- Pin exact versions for MCP packages, official SDKs, and container base images. Commit lock files with integrity hashes. Fail CI on high-severity vulnerabilities.
- Verify cryptographic signatures and provenance at install and startup for SDKs, plugins, tool manifests, and container images.
- Generate a Software Bill of Materials (SBOM) and Cryptographic Bill of Materials (CBOM) per release to trace affected deployments.
- Register approved remote and local MCP servers in Azure API Center and pull packages from private Azure Artifacts feeds.
- Treat the official MCP Registry as a minimally moderated directory, not an allowlist.
- Run MCP servers with least-privilege managed identities for Azure resources and Azure Firewall FQDN allowlists.

| Control | Service | Status |
|---|---|---|
| Private MCP registry | [Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server){ .svc .svc--azure } | [Generally available](https://azure.microsoft.com/en-us/updates?id=491990) |
| Private tool catalog | [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/private-tool-catalog) |
| Foundry MCP tool policies | [Azure Policy](https://learn.microsoft.com/en-us/azure/governance/policy/samples/built-in-policies){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/azure/governance/policy/samples/built-in-policies) |
| Private feeds and caching | [Azure Artifacts](https://learn.microsoft.com/en-us/azure/devops/artifacts/concepts/upstream-sources){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/devops/artifacts/concepts/upstream-sources) |
| Least-privilege runtime identity | [managed identities for Azure resources](https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/templates/microsoft.managedidentity/userassignedidentities) |
| FQDN egress allowlist | [Azure Firewall](https://learn.microsoft.com/en-us/azure/firewall/overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/firewall/features-by-sku) |
| MSIX local containment | [Windows on-device MCP containment](https://learn.microsoft.com/en-us/windows/ai/mcp/servers/mcp-containment){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/windows/ai/mcp/servers/mcp-containment) |

Microsoft crosswalk: [LLM03:2025](../llm/2025/llm03.md), [LLM04:2026](../llm/2026/llm04.md), [ASI04](../agentic/top10/asi04.md) · [Microsoft guide page](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/) · [OWASP entry](../mcp/top10/mcp04.md)

### MCP05 Command Injection and Execution

<span class="covl covl--partial">Partial coverage</span> Unvalidated tool arguments sent to shells or interpreters let attackers run arbitrary commands on the MCP server host.

- Never build shell commands from untrusted input. Use argument arrays (`shell=False`) or language-native APIs.
- Validate tool arguments server-side with JSON Schema 2020-12, command and argument allowlists, and canonicalized paths in an allowlisted directory.
- Run MCP servers as non-root users in minimal or distroless containers with read-only filesystems, seccomp or AppArmor, timeouts, and resource limits.
- Isolate untrusted code in Dynamic sessions MCP server and browsers in Browser automation tool with opt-in code execution. Keep opt-in code execution disabled unless reviewed.
- Treat Azure AI Content Safety Prompt Shields as an additional signal, not a primary control against command injection.
- Log tool calls with secret-redacted parameters to an immutable audit trail. Require human approval before destructive actions.

| Control | Service | Status |
|---|---|---|
| Gateway authentication and governance | [Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/mcp-server-overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/api-management/expose-existing-mcp-server) |
| Per-server tool allowlists and blocklists | [Azure AI Gateway](https://learn.microsoft.com/en-us/azure/ai-gateway/overview){ .svc .svc--azure } | [Generally available](https://github.com/Azure/aigateway/blob/main/labs/05-mcp-tool-controls/README.md) |
| Sandboxed code execution pools | [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/mcp-overview){ .svc .svc--azure } | [Preview](https://azure.microsoft.com/en-us/updates?id=512949) |
| Browser isolation with opt-in code execution | [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/browser-automation) |
| On-device MSIX local server containment | [Windows on-device MCP containment](https://learn.microsoft.com/en-us/windows/ai/mcp/servers/mcp-containment){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/windows/ai/mcp/servers/mcp-containment) |
| Additional prompt and document attack detection | [Azure AI Content Safety Prompt Shields](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection) |
| Outbound FQDN egress filtering | [Azure Firewall](https://learn.microsoft.com/en-us/azure/firewall/overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/firewall/features-by-sku) |

Microsoft crosswalk: [LLM05:2025](../llm/2025/llm05.md), [LLM01:2025](../llm/2025/llm01.md), [LLM10:2026](../llm/2026/llm10.md), [LLM01:2026](../llm/2026/llm01.md), [ASI05](../agentic/top10/asi05.md) · [Microsoft guide page](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/) · [OWASP entry](../mcp/top10/mcp05.md)

### MCP06 Intent Flow Subversion

<span class="covl covl--partial">Partial coverage</span> Malicious instructions in retrieved MCP resources or tool outputs can divert an agent to attacker actions.

- Treat every MCP resource, tool output, and retrieved document as untrusted data, never as instructions.
- Anchor the user's goal in trusted system context and enforce tool allowlists in Azure AI Gateway or Microsoft Foundry.
- In custom MCP clients, call Document attack detection on tool outputs. Microsoft Foundry MCP prompt agents lack documented tool-response guardrails, so enforce `allowed_tools`, `require_approval`, and Microsoft Defender for Cloud recommendations.
- Require explicit human confirmation of high-impact actions through Multi Round-Trip Requests (MRTR) and protect `requestState` with HMAC or AEAD.
- Enable AI threat protection with Defender XDR integration. Review Microsoft Defender XDR alerts and monitor tool sequences in Azure Monitor and Microsoft Sentinel for intent drift.

| Control | Service | Status |
|---|---|---|
| Untrusted document and output scanning | [Azure AI Content Safety Prompt Shields](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection) |
| Model-level Spotlighting (Chat Completions only) | [Azure AI Content Safety Prompt Shields](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-filter-prompt-shields) |
| Per-server tool allowlists and blocklists | [Azure AI Gateway](https://learn.microsoft.com/en-us/azure/ai-gateway/overview){ .svc .svc--azure } | [Generally available](https://github.com/Azure/aigateway/blob/main/labs/05-mcp-tool-controls/README.md) |
| Server-wide MCP content safety | [Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/mcp-server-overview){ .svc .svc--azure } | [Generally available](https://azure.microsoft.com/en-us/updates?id=562880) |
| Tool allowlists and approval gates | [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol) |
| AI threat protection with Defender XDR | [Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection) |
| Indirect injection approval recommendation | [Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/azure/defender-for-cloud/recommendations-reference-ai) |
| MCP allowed tools recommendation | [Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/azure/defender-for-cloud/recommendations-reference-ai) |
| Protected system-prompt storage | [Azure Key Vault](https://learn.microsoft.com/en-us/azure/key-vault/general/rbac-guide){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/key-vault/general/rbac-guide) |
| Outbound FQDN egress filtering | [Azure Firewall](https://learn.microsoft.com/en-us/azure/firewall/overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/firewall/features-by-sku) |

Microsoft crosswalk: [LLM01:2025](../llm/2025/llm01.md), [LLM01:2026](../llm/2026/llm01.md), [ASI01](../agentic/top10/asi01.md) · [Microsoft guide page](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) · [OWASP entry](../mcp/top10/mcp06.md)

### MCP07 Insufficient Authentication and Authorization

<span class="covl covl--full">Full coverage</span> Token passthrough, weak client registration, or no audience validation lets callers replay tokens across MCP servers or bypass per-tool checks.

- Create a separate Microsoft Entra ID app registration with a unique Application ID URI for each MCP server.
- Validate `aud` and required scopes on every request in Azure API Management and your MCP server.
- Enforce deny-by-default authorization per tool or operation. Never use opaque state handles as authentication.
- Use On-Behalf-Of OAuth flow for downstream APIs, not token passthrough.
- Use Client ID Metadata Documents (CIMD) instead of deprecated Dynamic Client Registration (DCR) where your authorization server supports it, such as Client ID Metadata Documents. Enforce RFC 9207 `iss` validation and credential binding in MCP clients.
- Deploy MCP servers in private subnets without public IP addresses. Limit inbound traffic to the gateway subnet when your gateway supports virtual network injection or integration.

| Control | Service | Status |
|---|---|---|
| Audience and scope validation at the gateway | [Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/mcp-server-overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/api-management/validate-azure-ad-token-policy) |
| Stateless 2026-07-28 MCP enforcement | [Azure AI Gateway](https://learn.microsoft.com/en-us/azure/ai-gateway/overview){ .svc .svc--azure } | [Generally available](https://github.com/Azure/aigateway/blob/main/labs/04-federate-mcp-tools/README.md) |
| Downstream tokens without passthrough | [Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/fundamentals/what-is-entra){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-on-behalf-of-flow) |
| Client ID Metadata Documents | [Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/fundamentals/what-is-entra){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/entra/agent-id/client-id-metadata-documents) |
| Agent identities and blueprints | [Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/what-are-agent-identities){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/entra/fundamentals/whats-new) |
| Conditional Access for agent identities and blueprints | [Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/what-are-agent-identities){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id) |
| Conditional Access Agent risk condition | [Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/what-are-agent-identities){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-autonomous-agents) |
| Built-in MCP authorization and Protected Resource Metadata | [Azure App Service](https://learn.microsoft.com/en-us/azure/app-service/configure-mcp-built-in){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/azure/app-service/configure-authentication-mcp) |
| Built-in MCP authorization and Protected Resource Metadata | [Azure Functions](https://learn.microsoft.com/en-us/azure/azure-functions/functions-bindings-mcp){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/azure/app-service/configure-authentication-mcp) |

Microsoft crosswalk: [LLM06:2025](../llm/2025/llm06.md), [LLM03:2026](../llm/2026/llm03.md), [ASI03](../agentic/top10/asi03.md), [ASI07](../agentic/top10/asi07.md) · [Microsoft guide page](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/) · [OWASP entry](../mcp/top10/mcp07.md)

### MCP08 Lack of Audit and Telemetry

<span class="covl covl--full">Full coverage</span> Without structured, tamper-evident logs and distributed traces, teams cannot detect active MCP attacks, scope breaches, or prove compliance.

- Send MCP server, Azure API Management, Microsoft Entra ID, and virtual network flow logs to Azure Monitor Log Analytics. Match retention to incident response and compliance needs.
- Propagate W3C Trace Context and Baggage in `_meta` when present under Model Context Protocol (MCP) specification 2026-07-28. Do not correlate traces on `Mcp-Session-Id`.
- Log tool calls, resource reads, and Multi Round-Trip Requests (MRTR) with redacted parameters.
- Store logs in append-only write-once, read-many (WORM) Azure Storage with hashes, least-privilege role-based access control (RBAC), and locked time-based retention.
- Correlate MCP telemetry with Microsoft Sentinel, Microsoft Defender for Cloud AI threat protection, Microsoft Defender XDR, and virtual network flow logs.

| Control | Service | Status |
|---|---|---|
| Centralized log ingestion and Kusto correlation | [Azure Monitor Log Analytics](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/log-analytics-overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/log-analytics-workspace-overview) |
| Distributed tracing with OpenTelemetry | [Azure Monitor Application Insights](https://learn.microsoft.com/en-us/azure/azure-monitor/app/app-insights-overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/azure-monitor/app/opentelemetry-enable) |
| Dashboards and alert rules | [Azure Monitor](https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/azure-monitor/alerts/alerts-types) |
| SIEM correlation and incident response | [Microsoft Sentinel](https://learn.microsoft.com/en-us/azure/sentinel/overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/sentinel/overview) |
| AI threat protection and Defender XDR alerts | [Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection) |
| Threat protection for Foundry AI agents | [Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/azure/defender-for-cloud/release-notes) |
| Agent observability and governance | [Microsoft Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/microsoft-agent-365/overview) |
| Tamper-evident append-only audit archive | [Azure Storage](https://learn.microsoft.com/en-us/azure/storage/common/storage-introduction){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/storage/blobs/immutable-storage-overview) |
| Virtual network flow logs and traffic analytics | [Azure Virtual Network](https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/network-watcher/vnet-flow-logs-overview) |

Microsoft crosswalk: [ASI08](../agentic/top10/asi08.md), [ASI09](../agentic/top10/asi09.md), [ASI10](../agentic/top10/asi10.md) · [Microsoft guide page](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/) · [OWASP entry](../mcp/top10/mcp08.md)

### MCP09 Shadow MCP Servers

<span class="covl covl--partial">Partial coverage</span> Unregistered or forgotten MCP servers bypass security review and expose internal tools and data outside central governance.

- Catalog every approved remote and local MCP server in Azure API Center as one allowlist source.
- Assign Built-in policies for approved and denied Foundry MCP tools. Add custom deny rules for approval tags.
- Deny public network access to MCP servers by default and require approved virtual networks.
- Run weekly Azure Resource Graph queries. Add Azure Resource Manager checks for Azure API Management MCP APIs and Azure Functions MCP triggers.
- Review Microsoft Defender for Cloud MCP recommendations and enforce a GitHub Copilot enterprise allowlist.

| Control | Service | Status |
|---|---|---|
| Private MCP inventory and allowlist source | [Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server){ .svc .svc--azure } | [Generally available](https://azure.microsoft.com/en-us/updates?id=491990) |
| Foundry private tool catalog | [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/private-tool-catalog) |
| Built-in Foundry MCP endpoint policies | [Azure Policy](https://learn.microsoft.com/en-us/azure/governance/policy/samples/built-in-policies){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/azure/governance/policy/samples/built-in-policies) |
| Custom deny rules for tags and settings | [Azure Policy](https://learn.microsoft.com/en-us/azure/governance/policy/samples/built-in-policies){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/governance/policy/concepts/effect-deny) |
| Scheduled discovery across Container Apps, Azure App Service, and session pools | [Azure Resource Graph](https://learn.microsoft.com/en-us/azure/governance/resource-graph/reference/supported-tables-resources){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/governance/resource-graph/reference/supported-tables-resources) |
| Agent discovery, posture, and MCP recommendations | [Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection){ .svc .svc--azure } | [Preview](https://learn.microsoft.com/en-us/azure/defender-for-cloud/recommendations-reference-ai) |
| Egress FQDN filtering for approved endpoints | [Azure Firewall](https://learn.microsoft.com/en-us/azure/firewall/overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/firewall/features-by-sku) |

Microsoft crosswalk: [LLM03:2025](../llm/2025/llm03.md), [LLM04:2026](../llm/2026/llm04.md), [ASI04](../agentic/top10/asi04.md) · [Microsoft guide page](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp09-shadow-servers/) · [OWASP entry](../mcp/top10/mcp09.md)

### MCP10 Context Injection and Over-Sharing

<span class="covl covl--partial">Partial coverage</span> Weak tenant isolation, shared caches, or unbound state handles can leak one caller's results, state, or data to another.

- Bind opaque state handles to verified callers with keys such as `{tenantId}:{userId}:{handleId}`. Expire handles after a short time to live (TTL).
- Set `cacheScope: "private"` on user-scoped or tenant-scoped results of the 6 cacheable MCP methods. Never cache MCP POST responses in a shared gateway cache without tenant and user identity in the key.
- Scope every state lookup and storage query to the verified tenant and user. Use Azure Managed Redis key prefixes and Azure Cosmos DB hierarchical partition keys. Add per-tenant Azure Virtual Network instances and Azure Private Link private endpoints when policy requires dedicated network boundaries.
- Keep task contexts ephemeral by default, purge expired contexts and retrieval embeddings, and detect instruction-like content before shared-memory storage.
- Treat personally identifiable information (PII) detection and response scanning as a final check, not isolation.

| Control | Service | Status |
|---|---|---|
| Validate Microsoft Entra ID tokens and forward tenant claims | [Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/mcp-server-overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/api-management/validate-azure-ad-token-policy) |
| Detect indirect prompt injection in documents and tool outputs | [Azure AI Content Safety Prompt Shields](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection) |
| Monitor AI data security posture across apps and agents | [Microsoft Purview](https://learn.microsoft.com/en-us/purview/data-security-posture-management-learn-about){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/purview/whats-new) |
| Audit and classify sensitive data for Microsoft Agent 365 | [Microsoft Purview](https://learn.microsoft.com/en-us/purview/data-security-posture-management-learn-about){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/purview/ai-agent-365) |
| Isolate state handles by tenant, user, and handle with short TTLs | [Azure Managed Redis](https://learn.microsoft.com/en-us/azure/redis/overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/redis/overview) |
| Partition persisted context and embeddings per tenant and user | [Azure Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/overview){ .svc .svc--azure } | [Generally available](https://azure.microsoft.com/en-us/updates?id=generally-available-azure-cosmos-db-hierarchical-partition-keys) |
| Separate tenant traffic with per-tenant virtual networks | [Azure Virtual Network](https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview) |
| Restrict backend data stores to private endpoints | [Azure Private Link private endpoint](https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview){ .svc .svc--azure } | [Generally available](https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview) |

Microsoft crosswalk: [LLM02:2025](../llm/2025/llm02.md), [LLM08:2025](../llm/2025/llm08.md), [LLM02:2026](../llm/2026/llm02.md), [LLM09:2026](../llm/2026/llm09.md), [ASI06](../agentic/top10/asi06.md) · [Microsoft guide page](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp10-context-oversharing/) · [OWASP entry](../mcp/top10/mcp10.md)

## AI defense capability families — Microsoft [Zero Trust catalog](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/catalog-ai-defense-capabilities) <span class="tag tag--off">official</span>

### 1. Govern, Assure, and Respond

The organizational layer ties every scenario together: unmanaged autonomy, overreliance on AI outputs, weak ownership of AI risk, regulatory noncompliance, and the absence of a repeatable way to model, test, and recover from AI-specific failures.

- **Design for accountable use** — define owners, decision rights, human review points, disclosure requirements, and limits on autonomous action.
- **Assure continuously** — maintain model cards and system documentation, conduct AI threat modeling, red-team and test/evaluate/validate/verify (TEVV) activities, and preserve evidence of release decisions.
- **Govern autonomous actions by risk tier** — classify actions by business impact and reversibility, and require graduated controls as impact rises—approval chains, dual authorization, deterministic validation before execution, reversible-only constraints, action replay for reconstruction, and an emergency-stop path that can halt or roll back…
- **Prepare to respond** — maintain an AI asset inventory and AI-BOM, rehearse incident playbooks and kill switches, and limit unnecessary public release of technical or model details.

**Technologies:** Microsoft Purview Data Security Posture Management (DSPM) · Microsoft Foundry Control Plane · Foundry evaluations and guardrails · AI asset inventory and AI-BOM · Logging, attribution, and audit trails

**OWASP LLM Top 10 (2025):** [LLM06:2025](../llm/2025/llm06.md), [LLM09:2025](../llm/2025/llm09.md) — Maps to LLM06 Excessive Agency and LLM09 Misinformation. Governance, approval gates, human oversight, disclosure, red-teaming, and incident response reduce unmanaged autonomy and help prevent users or downstream processes from treating incorrect or misleading model output as authoritative. [Source](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/govern-assure-respond)

### 2. Supply-chain and Provenance

This group addresses trust placed in upstream components — pre-trained models, datasets, open-source libraries, plugins, agent tools, and MCP directories. It counters rug-pull tool swaps, open-source Supply-chain compromise, poisoned models on public hubs, tampered training data, and malicious or renamed tools introduced after initial approval.

- **Record provenance** — generate SBOM and AI-BOM records, document training and transformation lineage, and retain ownership, source, license, and approval metadata.
- **Verify integrity** — sign artifacts, validate checksums and signatures before loading, pin approved versions, and use trusted registries with controlled promotion.
- **Test and recover** — scan dependencies and model files, restrict unsafe deserialization and library loading, sandbox third-party evaluations, and preserve clean rollback checkpoints.

**Technologies:** Azure Machine Learning registries and model registry · Azure Artifacts · GitHub Dependabot and code-scanning services · Microsoft Purview and Collibra · Azure Machine Learning MLOps · Artifact signing, checksums, and AI-BOM

**OWASP LLM Top 10 (2025):** [LLM03:2025](../llm/2025/llm03.md), [LLM04:2025](../llm/2025/llm04.md) — Maps to LLM03 Supply Chain and LLM04 Data and Model Poisoning by controlling the integrity of models, datasets, libraries, plugins, and agent tools before they are trusted. Version pinning, trusted registries, artifact signing, training-data change management, and provenance records reduce poisoned components, malicious updates, and rug-pull tool swaps. [Source](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/supply-chain-provenance)

### 3. Identity, Access, and Least Privilege

This group addresses the implicit trust that users, agents, plugins, and tools extend to one another. Every user, agent, plugin, and callable tool receives a verified identity, explicit authorization, and the minimum rights required.

- **Verify every principal** — use strong authentication, unique agent identities, managed or federated workload identities, and attributes that support context-aware access decisions.
- **Minimize privilege** — issue scoped, short-lived tokens; restrict model, registry, data, plugin, and tool permissions; and review or remove unused access.
- **Control consequential actions** — define agent-to-agent trust explicitly, require fresh approval for high-risk operations, and limit query rate and volume per principal.

**Technologies:** Microsoft Entra ID · Microsoft Entra Agent ID · Azure role-based access control (Azure RBAC) and Azure Policy · Microsoft Defender for Identity · Approval gates and per-tool authorization

**OWASP LLM Top 10 (2025):** [LLM06:2025](../llm/2025/llm06.md) — Primarily maps to LLM06 Excessive Agency by constraining what agents, plugins, and tools can do. Least-privilege scopes, explicit approval for high-risk actions, short-lived tokens, and unique agent identities reduce unauthorized tool use and confused-deputy behavior. [Source](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/identity-access-least-privilege)

### 4. Input, Context, and Retrieval Hygiene

Every prompt, document, retrieved chunk, tool result, and memory write is treated as untrusted input. This group counters direct and indirect prompt injection, memory and context poisoning, poisoned retrieval content, hidden instructions in documents or webpages, and grounding-data compromise in the retrieval layer.

- **Detect and sanitize** — apply prompt-attack detection, content filtering, Unicode normalization, hidden-markup removal, and restoration techniques for adversarial perturbations.
- **Separate instructions from data** — preserve message roles and source metadata, segment untrusted content, and extract only schema-valid fields instead of injecting raw content into instruction channels.
- **Secure retrieval and memory** — ingest verified sources, enforce document and vector-store access controls, score trust and freshness, and allow memory reads or writes only through typed, policy-checked interfaces.
- **Make memory recoverable and time-bound** — version memory snapshots and log every write; provide rollback so a poisoning event can be rewound to a known-good state; expire, re-embed, or revalidate entries on a schedule to prevent long-term drift; and retain read and write lineage so a corrupted decision can be traced to the memory that…

**Technologies:** Microsoft Foundry guardrails and Azure AI Content Safety · Azure AI Search · Microsoft Defender for Cloud Apps and secure web or email gateways · AI security scanners and adversarial test harnesses · Sanitization, segmentation, and typed memory controls

**OWASP LLM Top 10 (2025):** [LLM01:2025](../llm/2025/llm01.md), [LLM08:2025](../llm/2025/llm08.md) — Maps to LLM01 Prompt Injection and LLM08 Vector and Embedding Weaknesses by treating prompts, retrieved content, documents, memory, and tool results as untrusted. Prompt-attack detection, sanitization, source scoring, access controls, and retrieval validation reduce direct and indirect injection and insecure grounding paths. [Source](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/input-context-retrieval-hygiene)

### 5. Model Hardening and Alignment

This group addresses weaknesses in the model itself — susceptibility to jailbreaks, backdoor triggers, memorized secrets, and poisoned training data. It improves behavioral resistance, but it should be treated as one layer of defense alongside input controls, runtime containment, monitoring, and human oversight.

- **Shape intended behavior** — use alignment tuning, preference and refusal data, adversarial examples, and ensemble or other robustness techniques appropriate to the use case.
- **Protect training and model integrity** — sanitize and version training data, use privacy-preserving techniques where appropriate, and test for backdoors, memorization, and unexplained model changes.
- **Measure over time** — gate releases with representative and adversarial evaluations, monitor drift and safety regressions, and roll back or quarantine models that depart from approved baselines.

**Technologies:** Azure OpenAI in Microsoft Foundry Models · Microsoft Foundry evaluations and control plane · Azure Machine Learning · Model anomaly and backdoor detection · Alignment tuning, adversarial training, and privacy-preserving training

**OWASP LLM Top 10 (2025):** [LLM01:2025](../llm/2025/llm01.md), [LLM04:2025](../llm/2025/llm04.md), [LLM09:2025](../llm/2025/llm09.md) — Maps primarily to LLM04 Data and Model Poisoning, with supporting relevance to LLM01 Prompt Injection and LLM09 Misinformation. Model validation, adversarial evaluation, backdoor and drift detection, and secure MLOps improve behavioral robustness, while surrounding controls remain necessary. [Source](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/model-hardening-alignment)

### 6. Runtime Isolation and Sandboxing

What the AI and its tools can actually do at execution time. Contains insecure output handling, vulnerable plugins, excessive agency, agent sprawl, and grounding-driven harmful actions.

- **Isolate execution** — run generated code and third-party components in hardened containers, sandboxes, or confidential environments with restricted filesystems, resources, libraries, and lifetimes.
- **Mediate capabilities** — place schemas, argument validation, authorization, quotas, and approval gates in front of plugins and tools instead of exposing general shell, database, or network access.
- **Contain communications** — segment agents, services, and environments; use private connectivity and egress allow lists; and separate development, test, production, internal, and external trust zones.

**Technologies:** Azure Container Instances, Azure Kubernetes Service, and container runtimes · Azure API Management · Azure Confidential Computing · Azure network security services · Sandboxes, API wrappers, and capability mediation

**OWASP LLM Top 10 (2025):** [LLM05:2025](../llm/2025/llm05.md), [LLM06:2025](../llm/2025/llm06.md) — Maps to LLM05 Improper Output Handling and LLM06 Excessive Agency by constraining how generated code, plugins, tools, and agents execute. Isolation, capability mediation, egress controls, and approval gates prevent model output or tool calls from becoming uncontrolled production actions. [Source](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/runtime-isolation-sandboxing)

### 7. Output Safety and Downstream Handling

The model’s output is treated as untrusted input to the next system. This group counters insecure output handling such as XSS and command injection, sensitive-information disclosure, and exfiltration through rendered output.

- **Render safely** — apply context-aware encoding and escaping, sanitize structured content, and prevent generated text from being executed or interpreted as application control flow.
- **Validate and protect data** — enforce schemas and allowed values, scan for secrets and regulated information, redact or block sensitive content, and apply classification-based handling.
- **Preserve accountability** — require confirmation before sending, executing, purchasing, deploying, or changing permissions, and retain provenance or watermarking where generated-content traceability is required.

**Technologies:** Microsoft Purview Data Loss Prevention (DLP) and Information Protection · Azure Web Application Firewall (WAF) · Schema validation and constrained decoding · Context-aware output encoding and safe rendering · Prompt and response auditing

**OWASP LLM Top 10 (2025):** [LLM02:2025](../llm/2025/llm02.md), [LLM05:2025](../llm/2025/llm05.md) — Maps to LLM05 Improper Output Handling and LLM02 Sensitive Information Disclosure by treating model output as untrusted input to downstream systems. Encoding, schema validation, DLP, redaction, safe rendering, and confirmation for high-risk actions reduce injection, disclosure, and unsafe automation. [Source](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/output-safety-downstream-handling)

### 8. Monitoring, Detection, and Forensics

Assume compromise. See it and trace it. This cross-cutting visibility layer supports rug-pull detection, denial-of-service spotting, model-theft alerting, agent-collusion profiling, and grounding-drift detection.

- **Build end-to-end observability** — Centralize logs, metrics, traces, prompt and response events, retrieval records, tool calls, policy decisions, and lineage with appropriate privacy and retention controls.
- **Maintain AI security posture continuously** — Discover and reconcile AI assets - models, agents, endpoints, plugins, and connectors - and flag unsanctioned or shadow AI. Score AI systems for misconfiguration, over-permissioning, and exposure. Monitor configuration and ownership against policy baselines.
- **Detect abnormal behavior** — Baseline agent fan-out, query patterns, resource use, failures, denials, and model behavior. Correlate anomalies with identity, application, network, and cloud signals.
- **Support investigation and response** — Use canary or honey tokens, clone and fingerprint analytics, AI-specific threat intelligence, tamper-resistant audit trails, and automated containment playbooks.

**Technologies:** Microsoft Sentinel · Microsoft Defender for Cloud · Azure Monitor and Application Insights · Microsoft Foundry Control Plane observability · Azure API Management analytics · AI Security Posture Management · Clone, fingerprint, canary, and collusion detection

**OWASP LLM Top 10 (2025):** [LLM02:2025](../llm/2025/llm02.md), [LLM06:2025](../llm/2025/llm06.md), [LLM10:2025](../llm/2025/llm10.md) — Provides cross-cutting detection support, especially for LLM02 Sensitive Information Disclosure, LLM06 Excessive Agency, and LLM10 Unbounded Consumption. Centralized telemetry for prompts, context, tool calls, outputs, agent behavior, and resource use enables detection and investigation; monitoring is a supporting control rather than a one-to-one mitigation category in the Top 10. [Source](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/monitoring-detection-forensics)

### 9. Resource Governance and Abuse Prevention

Availability and budget. Counters model denial-of-service and wallet attacks, runaway agent loops, and resource exhaustion from pathological prompts or high concurrency.

- **Limit requests and consumption** — enforce identity-aware rate limits, quotas, concurrency limits, input and output size caps, token ceilings, and per-task cost thresholds.
- **Bound autonomous execution** — cap steps, recursion depth, spawned agents, tool calls, elapsed time, retries, and total spend; provide cancellation and idempotent recovery.
- **Protect service and budget** — combine bounded autoscale with queues, backpressure, load shedding, circuit breakers, graceful degradation, budget alerts, anomaly detection, and controlled shutdown procedures.

**Technologies:** Azure API Management · Azure Monitor and Azure resource autoscale · Microsoft Cost Management · Foundry Control Plane cost and token oversight · Bounded execution and graceful degradation

**OWASP LLM Top 10 (2025):** [LLM10:2025](../llm/2025/llm10.md) — Maps directly to LLM10 Unbounded Consumption by limiting token use, query volume, recursion, spawned agents, concurrency, and cost exposure. These controls also reduce the impact of excessive agency when autonomous work would otherwise amplify an error or attack. [Source](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/resource-governance-abuse-prevention)
