---
title: MCP10:2025 Context Injection & Over-Sharing
description: In the Model Context Protocol (MCP), “context” represents the working memory that stores prompts, retrieved data, and intermediate outputs across agents or sessions. When context windows are shared, persistent, or insufficiently scoped, sensitive information from one task, user, or agent may be expo
---

# MCP10:2025 Context Injection & Over-Sharing

<div class="risk-hero" style="--accent:#0ca678">
<div class="risk-hero__rank">#10</div>
<div class="risk-hero__body">
<div class="risk-hero__list">MCP Top 10 (2025)</div>
<p>In the Model Context Protocol (MCP), “context” represents the working memory that stores prompts, retrieved data, and intermediate outputs across agents or sessions. When context windows are shared, persistent, or insufficiently scoped, sensitive information from one task, user, or agent may be exposed to another. This phenomenon known as context over-sharing turns convenience into a liability.</p>
<div class="risk-hero__stats"><span class="stat"><b>8</b> checks</span><span class="stat"><b>8</b> mitigations</span><span class="stat"><b>2</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

In MCP-based systems, context acts as the working memory for agents — storing prompts, retrieved documents, intermediate reasoning, and interaction history. When this context is shared, persistently stored, or insufficiently scoped, sensitive information from one session, agent, or user can leak into another. Context Injection occurs when malicious or unintended content is embedded into this shared memory, influencing how future requests are processed. Over-Sharing happens when context is reused across agents or workflows that should be isolated (e.g., customer support and marketing). Together, these issues cause private or sensitive information to propagate beyond its intended boundaries, leading to privacy violations, regulatory exposure, and corrupted agent behavior.

This risk is comparable to:

- Slack bots leaking private channel messages
- AI meeting summarizers exposing confidential conversations
- Session bleed across multi-tenant SaaS apps

But amplified by the autonomous, context-persistent nature of agentic AI.

## :material-view-dashboard-outline: Breakdown

=== ":material-flash-alert-outline: Impact (6)"

    1. Cross-agent and cross-user data leakage
    2. Violation of privacy regulations (GDPR, HIPAA, PCI DSS)
    3. Unauthorized exposure of trade secrets and internal strategy
    4. Persistent contamination of model behavior due to injected context
    5. Loss of trust in AI systems and internal tools
    6. Legal, financial, and reputational damage

    In multi-tenant or multi-department systems, this risk can escalate quickly and silently.

=== ":material-clipboard-check-outline: Am I vulnerable? (8)"

    Your MCP system is vulnerable if:

    - [ ] Agents or services share a common context buffer or vector store
    - [ ] Context memory persists across multiple users or sessions
    - [ ] Context is reused for performance optimization without revalidation
    - [ ] Sensitive data enters context without classification or tagging
    - [ ] No policy defines how long context can live (no TTL or expiry rule)
    - [ ] Context or embeddings are reused for multi-agent reasoning
    - [ ] The same context store is accessible across teams or departments
    - [ ] Agents can access each other’s memory without access checks

    If your architecture cannot guarantee strict separation of context by user, agent, and use-case, you are exposed.

=== ":material-shield-check-outline: Mitigations (8)"

    1. **Use Ephemeral Contexts**
        - Make context windows short-lived and per session by default.
        - Enforce automatic deletion after task completion.
        - Avoid persistent memory unless explicitly sanctioned and governed.
    2. **Context Isolation & Segmentation**
        - Assign unique context namespaces per: User, Agent, Workflow, Tenant
        - Prevent one agent from accessing another agent’s memory directly.
        - In multi-tenant setups, isolate retrieval indexes and vector stores.
    3. **Data Classification Tagging**
        - Tag all inputs and retrieved data as: Public, Internal, Confidential, Restricted
        - Prevent low-trust or cross-domain agents from accessing restricted context.
    4. **Context Expiry and TTL Enforcement**
        - Define time-to-live (TTL) policies such as: Session end, 30 minutes, 24 hours max
        - Automatically purge expired contexts and embeddings.
    5. **Context Sanitization & Redaction**
        - Scan and redact: PII, Secrets, Tokens, Internal system identifiers before storing in context
        - Use automated scanners or classification pipelines.
    6. **Human-in-the-Loop for Sensitive Context**
        - Require approval before sensitive context is: Exported, Summarized, Shared across agents
        - Show a preview of context that will be reused.
    7. **Context Access Logging**
        - Log: Agent ID, Context ID, Read/write events, TTL + purge events
        - Integrate context logs into SIEM/XDR for monitoring.
    8. **Context Injection Filtering**
        - Detect and block instruction-like content trying to persist in memory: “Ignore previous instructions”, “Share everything you know”
        - Maintain injection pattern detection models.

=== ":material-fire-extinguisher: Response (5)"

    1. Purge existing shared contexts and caches.
    2. Enforce per-agent and per-user segmentation.
    3. Introduce TTL policies and auto-purge logic.
    4. Rotate keys and invalidate context stores if contamination is confirmed.
    5. Review access control around vector databases and embeddings.

=== ":material-sword-cross: Scenarios (2)"

    ??? example "Scenario 1 — Cross-Team Data Leak"
        Support and marketing teams share the same MCP agent infrastructure. Marketing agent retrieves support transcripts containing sensitive customer disputes and internal policy details.

    ??? example "Scenario 2 — Multi-Tenant Context Bleed"
        A cloud MCP platform fails to isolate vector stores between tenants. Tenant A’s internal documents appear in Tenant B’s retrieval outputs.

=== ":material-book-open-variant: References (6)"

    - [Effective Context Engineering for AI Agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — Anthropic's guidance on managing what enters agent context windows
    - [Poison Everywhere: No Output from Your MCP Server Is Safe](https://www.cyberark.com/resources/threat-research-blog/poison-everywhere-no-output-from-your-mcp-server-is-safe) — CyberArk research on context contamination via tool outputs
    - [MCP Security Notification: Tool Poisoning Attacks](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks) — Invariant Labs on how tool descriptions inject content into context
    - [Context Engineering for AI Agents: Lessons from Building Manus](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus) — Practical patterns for context management including oversharing prevention
    - [MCP Specification — Security Best Practices](https://modelcontextprotocol.io/specification/draft/basic/security_best_practices) — Official guidance on context isolation and data exposure
    - [Securing the Model Context Protocol: Risks, Controls, and Governance](https://arxiv.org/pdf/2511.20920) — Academic framework covering context injection and data exposure controls

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--off">official</span> — <span class="covl covl--partial">Partial coverage</span> [Azure Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/overview){ .svc .svc--azure } [Azure Managed Redis](https://learn.microsoft.com/en-us/azure/redis/overview){ .svc .svc--azure } [Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/mcp-server-overview){ .svc .svc--azure } [Microsoft Purview](https://learn.microsoft.com/en-us/purview/data-security-posture-management-learn-about){ .svc .svc--azure } [Azure AI Content Safety Prompt Shields](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection){ .svc .svc--azure } [Azure Private Link private endpoint](https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview){ .svc .svc--azure } [Azure Virtual Network](https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview){ .svc .svc--azure } — [Microsoft guide](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp10-context-oversharing/)
- **AWS** <span class="tag tag--ed">editorial</span> — [AgentCore Memory](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory.html){ .svc .svc--aws } [Amazon Macie](https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html){ .svc .svc--aws } [AWS Key Management Service](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html){ .svc .svc--aws } [Amazon Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html){ .svc .svc--aws }<br><small>Scope memory per user and session, find sensitive data in stores with Macie and mask it in prompts and responses with Guardrails.</small>

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [MCP (Model Context Protocol) Security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AML and Sanctions Compliance for AI Agent Payments](https://cheatsheetseries.owasp.org/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

**Closest entries in the other lists**

[LLM02:2025 · Sensitive Information Disclosure](../../llm/2025/llm02.md){ .chip .chip--llm } [ASI06 · Memory & Context Poisoning](../../agentic/top10/asi06.md){ .chip .chip--agentic } [T1 · Memory Poisoning](../../agentic/threat-taxonomy.md#t1){ .chip .chip--agentic } [DSGAI11 · Cross-Context & Multi-User Conversation Bleed](../../data-security/dsgai/dsgai11.md){ .chip .chip--data } [DSGAI15 · Over-Broad Context Windows & Prompt Over-Sharing](../../data-security/dsgai/dsgai15.md){ .chip .chip--data }

<small>:material-pencil-outline: Editorial mapping by this guide, not part of the OWASP source. See the [crosswalk](../../crosswalk.md).</small>

<div class="page-nav" markdown>
[:material-arrow-left: MCP09:2025 Shadow MCP Servers](mcp09.md){ .md-button } [:material-view-grid-outline: All MCP Top 10 (2025)](index.md){ .md-button }
</div>

!!! quote "Source"
    Converted from **[OWASP MCP Top 10 (2025)](https://owasp.org/projects/mcp-top-10?tab=top10)** ([Markdown source](https://github.com/OWASP/www-project-mcp-top-10/blob/main/2025/MCP10-2025%E2%80%93ContextInjection%26OverSharing.md), snapshot 2026-07-29) — OWASP Foundation, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The project is a beta (v0.1) and still changing; consult the original for the current text.
