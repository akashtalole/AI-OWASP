---
title: LLM03:2026 Excessive Agency
description: 'An LLM-based system is often granted a degree of agency by its developer: the ability to call functions or interface with other systems via tools (also called extensions, plugins, or skills by different vendors) to undertake actions in response to a prompt.'
---

# LLM03:2026 Excessive Agency

<div class="risk-hero" style="--accent:#6f42c1">
<div class="risk-hero__rank">#3</div>
<div class="risk-hero__body">
<div class="risk-hero__list">LLM Top 10 (2026)</div>
<p>An LLM-based system is often granted a degree of agency by its developer: the ability to call functions or interface with other systems via tools (also called extensions, plugins, or skills by different vendors) to undertake actions in response to a prompt.</p>
<div class="risk-hero__stats"><span class="stat"><b>6</b> examples</span><span class="stat"><b>9</b> mitigations</span><span class="stat"><b>1</b> scenarios</span></div>
</div>
</div>

## :material-text-box-outline: Description

An LLM-based system is often granted a degree of agency by its developer: the ability to call functions or interface with other systems via tools (also called extensions, plugins, or skills by different vendors) to undertake actions in response to a prompt. An LLM agent may also select which tool to invoke dynamically, based on the input prompt or prior LLM output. Agent-based systems will typically make repeated calls to an LLM using output from previous invocations to ground and direct subsequent invocations.

Excessive Agency is the vulnerability that enables damaging actions to be performed in response to unexpected, ambiguous or manipulated outputs from an LLM, regardless of what is causing the LLM to malfunction. Common triggers include:

- hallucination/confabulation caused by poorly-engineered benign prompts, or just a poorly-performing/misaligned model,
- direct/indirect prompt injection from a malicious user, an earlier invocation of a malicious/compromised tool, or (in multi-agent/collaborative systems) a malicious/compromised peer agent.

The root cause of Excessive Agency is typically one or more of:

- excessive functionality,
- excessive permissions,
- excessive autonomy.

Excessive Agency can lead to a broad range of impacts across the confidentiality, integrity and availability spectrum, and is dependent on which systems an LLM-based app is able to interact with. Within the context of agentic systems, Excessive Agency can manifest as [ASI02](../../agentic/top10/asi02.md "Tool Misuse and Exploitation"): Tool Misuse & Exploitation, [ASI03](../../agentic/top10/asi03.md "Identity and Privilege Abuse"): Identity & Privilege Abuse and [ASI08](../../agentic/top10/asi08.md "Cascading Failures"): Cascading Failures.

Note: Excessive Agency differs from Improper Output Handling which is concerned with insufficient scrutiny of LLM outputs. Sanitization of model inputs and outputs is not a root control for Excessive Agency and is covered by [LLM01:2026](llm01.md "Prompt Injection") Prompt Injection for inputs and [LLM10:2026](llm10.md "Improper Output Handling") Improper Output Handling for outputs.

## :material-view-dashboard-outline: Breakdown

=== ":material-alert-outline: Examples (6)"

    1. **Excessive Functionality** — An LLM agent has access to tools which include functions that are not needed for the intended operation of the system. For example, a developer needs to grant an LLM agent the ability to read documents from a repository, but the third-party tool they choose to use also includes the ability to modify and delete documents.
    2. **Excessive Functionality** — A tool may have been trialed during a development phase and dropped in favor of a better alternative, but the original tool remains available to the LLM agent.
    3. **Excessive Functionality** — An LLM tool with open-ended functionality fails to properly filter the input instructions for commands outside what's necessary for the intended operation of the application. E.g., a tool to run one specific shell command fails to properly prevent other shell commands from being executed.
    4. **Excessive Permissions** — An LLM tool has permissions on downstream systems that are not needed for the intended operation of the application. E.g., a tool intended to read data connects to a database server using an identity that not only has SELECT permissions, but also UPDATE, INSERT and DELETE permissions.
    5. **Excessive Permissions** — An LLM tool that is designed to perform operations in the context of an individual user accesses downstream systems with a generic high-privileged identity. E.g., a tool to read the current user's document store connects to the document repository with a privileged account that has access to files belonging to all users.
    6. **Excessive Autonomy** — An LLM-based application or tool fails to independently verify and approve high-impact actions. E.g., a tool that allows a user's documents to be deleted performs deletions without any confirmation from the user.

=== ":material-shield-check-outline: Mitigations (9)"

    The following actions can prevent Excessive Agency:

    1. **Minimize tools** — Limit the tools that LLM agents are allowed to call to only the minimum necessary. For example, if an LLM-based system does not require the ability to fetch the contents of a URL then such a tool should not be offered to the LLM agent.
    2. **Minimize tool functionality** — Limit the functions that are implemented in LLM tools to the minimum necessary. For example, a tool that accesses a user's mailbox to summarize emails may only require the ability to read emails, so the tool should not contain other functionality such as deleting or sending messages.
    3. **Avoid open-ended tools** — Avoid the use of open-ended tools where possible (e.g., run a shell command, fetch a URL, etc.) and use tools with more granular functionality. For example, an LLM-based app may need to write some output to a file. If this were implemented using a tool to run a shell function then the scope for undesirable actions is very large (any other shell command could be executed). A more secure alternative would be to build a specific file-writing tool that only implements that specific functionality. Tools should define a strict schema for any input parameters, and validate contents prior to use.
    4. **Minimize tool permissions** — Limit the permissions that LLM tools are granted to other systems to the minimum necessary in order to limit the scope of undesirable actions. For example, an LLM agent that uses a product database in order to make purchase recommendations to a customer might only need read access to a 'products' table. It should not have access to other tables, nor the ability to insert, update or delete records. This should be enforced by applying appropriate database permissions for the identity that the LLM tool uses to connect to the database.
    5. **Execute tools in user's context** — Track user authorization and security scope to ensure actions taken on behalf of a user are executed on downstream systems in the context of that specific user, and with the minimum privileges necessary. For example, an LLM tool that reads a user's code repo should require the user to authenticate via OAuth and with the minimum scope required. In delegated or multi-agent workflows, preserve the original user context and authorization scope across chained tool or agent calls, rather than relying only on the permissions of the calling agent or service identity.
    6. **Require user approval** — Use human-in-the-loop control to require a human to approve high-impact actions before they are taken. This may be implemented in a downstream system (outside the scope of the LLM application) or within the LLM tool itself. For example, an LLM-based app that creates and posts social media content on behalf of a user should include a user approval routine within the tool that implements the 'post' operation.
    7. **Complete mediation** — Implement authorization in logic rather than relying on an LLM to decide if an action is allowed or not. Enforce the complete mediation principle so that all requests made to downstream systems are validated against security policies by the tool, by an independent pre-execution policy decision point between the tool and the downstream system, or by the downstream system itself. Such policies can help manage cases where an agent's nominally-permitted action is contextually unsafe. A graduated enforcement policy (audit, warn, block, escalate) permits low-consequence or easily reversible actions to auto-approve, while high-consequence or irreversible ones route to human review. For example, a customer service chatbot can auto-process a refund as store credit (which is recoverable), while an irreversible action such as an external payout routes to human approval. The following options will not prevent Excessive Agency but can limit the level of damage caused:
    8. **Monitor tool use** — Log and monitor the activity of LLM tools and downstream systems to identify where undesirable actions are taking place, and respond accordingly.
    9. **Rate limiting** — Establish thresholds around the invocation of tools and implement circuit breakers that halt, rate-limit or escalate for human review if those thresholds are exceeded. Simple thresholds could be based on the number of invocations, whereas context-aware thresholds could be based on the cumulative value of an input parameter to a tool.

=== ":material-sword-cross: Scenarios (1)"

    ??? example "Scenario #1"
        Hijacked Email Assistant An LLM-based personal assistant app is granted access to an individual's mailbox via a tool in order to summarize the content of incoming emails. To achieve this functionality, the tool requires the ability to read messages, but the tool the system developer has chosen to use also contains functions for sending messages. The app is also vulnerable to an indirect prompt injection attack, whereby a maliciously-crafted incoming email tricks the LLM into commanding the agent to scan the user's inbox for sensitive information and forward it to the attacker's email address. This could be avoided by: Alternatively, the damage caused could be reduced by implementing rate limiting on the mail-sending interface.

        - eliminating excessive functionality by using a tool that only implements mail-reading capabilities,
        - eliminating excessive permissions by authenticating to the user's email service via an OAuth session with a read-only scope, and/or
        - eliminating excessive autonomy by requiring the user to manually review and hit 'send' on every mail drafted by the LLM tool.

## :material-cloud-outline: On Azure and AWS

- **Azure** <span class="tag tag--off">official</span> — [1. Govern, Assure, and Respond](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/govern-assure-respond) · [3. Identity, Access, and Least Privilege](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/identity-access-least-privilege) · [6. Runtime Isolation and Sandboxing](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/runtime-isolation-sandboxing) · [8. Monitoring, Detection, and Forensics](https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-defense-capabilities/monitoring-detection-forensics) <small>(via LLM06:2025)</small><br><small>Microsoft Zero Trust AI defense capability families.</small>
- **AWS** <span class="tag tag--off">official</span> — [1.1 Use deterministic execution logic unless AI is needed](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-system-design.html#best-practices-1-deterministic-execution-logic) · [1.2 Determine agent scoping](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-system-design.html#best-practices-1-agent-scoping) · [2.1 Conduct threat modeling](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html#best-practices-2-threat-modeling) · [2.3 Implement adaptive authentication](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html#best-practices-2-adaptive-authentication) · [5.2 Restrict AI operations against sensitive systems](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-data.html#best-practices-5-restrict-ai-operations) · … <small>(via LLM06:2025)</small><br><small>14 AWS Prescriptive Guidance practices mapped to LLM06:2025.</small>

Official = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings](../../cloud/index.md).

## :material-scale-balance: Compliance frameworks

| Framework | Controls |
|---|---|
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | `GV-1.7` `MP-2.3` `MS-2.5` `MG-2.2` |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | `A.6.1.2` `A.6.2.3` `A.5.2` `5` |
| [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) | `Art. 9` `Art. 14` `Art. 29` |
| [MITRE ATLAS](https://atlas.mitre.org) | [`AML.T0053`](https://atlas.mitre.org/techniques/AML.T0053) [`AML.T0126`](https://atlas.mitre.org/techniques/AML.T0126) |

100 mappings to 26 frameworks in the [OWASP GenAI Security crosswalk](https://genai-security-project.github.io/crosswalk/) v4.0.0, most of them unreviewed proposals. [Every framework, with CSV export](https://akashtalole.github.io/AI-OWASP/grc.html?tab=frameworks&risk=LLM03:2026) · [how the frameworks compare](../../governance/frameworks.md).

## :material-file-document-check-outline: OWASP Cheat Sheets

- [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [MCP (Model Context Protocol) Security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>
- [AML and Sanctions Compliance for AI Agent Payments](https://cheatsheetseries.owasp.org/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.html) <small>(AI cheat sheet for the same components)</small>

## :material-link-variant: Related risks across OWASP lists

[LLM01:2026 · Prompt Injection](llm01.md){ .chip .chip--llm } [LLM10:2026 · Improper Output Handling](llm10.md){ .chip .chip--llm } [ASI02 · Tool Misuse and Exploitation](../../agentic/top10/asi02.md){ .chip .chip--agentic } [ASI03 · Identity and Privilege Abuse](../../agentic/top10/asi03.md){ .chip .chip--agentic } [ASI08 · Cascading Failures](../../agentic/top10/asi08.md){ .chip .chip--agentic }

<div class="page-nav" markdown>
[:material-arrow-left: LLM02:2026 Sensitive Information Disclosure](llm02.md){ .md-button } [:material-view-grid-outline: All LLM Top 10 (2026)](index.md){ .md-button } [LLM04:2026 Supply Chain :material-arrow-right:](llm04.md){ .md-button }
</div>

!!! quote "Source"
    Extracted from **[OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/)**, pages 23–26 ([PDF](https://genai.owasp.org/download/56857/#page=23)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
