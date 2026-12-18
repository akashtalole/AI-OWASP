---
title: AI security monitoring
description: 34 OWASP-mapped detections for LLM, agent and MCP telemetry, the events they need, and a test bench of attacks they catch, with a browser console and a command-line runner.
---

# :material-radar: AI security monitoring

<p class="lead">Prevention fails sometimes; monitoring is how you find out. This page lists the telemetry an AI system should emit, 34 detections over it mapped to the OWASP AI risk lists, and 15 attacks they are tested against.</p>

[:material-view-dashboard-variant-outline: Design and test your own monitor](https://akashtalole.github.io/AI-OWASP/monitor.html){ .md-button .md-button--primary } [:material-download: aimon.py command-line runner](https://akashtalole.github.io/AI-OWASP/downloads/aimon/aimon.py){ .md-button }

```mermaid
flowchart LR
  A[Your AI system<br>prompts, model calls, tools,<br>retrieval, memory, agents] --> B[OpenTelemetry<br>GenAI spans + aimon events]
  B --> C[aimon detections<br>34 rules]
  C --> D[Alerts<br>OWASP risk ids]
  D --> E[Runbook, webhook, SIEM]
  F[Attack range<br>simulated day] -.tests.-> C
```

## How it works

- **Detections are data.** Each rule names the events it watches and the conditions that must hold: a pattern, an allowlist, a threshold over a time window, or a sequence (a high-risk action shortly after injected content in the same session). Rules live in `sources/monitoring.yml`.
- **One rule language, two engines.** The explorer runs the rules in the browser; `aimon.py` runs the same rules from the command line, in CI or on a live log. Every build replays the test bench through both and requires identical alerts.
- **Tested, not assumed.** The build replays 15 attacks into a simulated day of 320 events. It fails if an attack is missed, if a rule never fires, or if normal traffic raises an alert.

## What to log

The events the detections read, and where they come from in the [OpenTelemetry GenAI semantic conventions](https://github.com/open-telemetry/semantic-conventions-genai) (still in development).

| Event | Fields | OpenTelemetry source | Detections |
|---|---|---|---|
| **User prompt** `prompt` | `user` `session` `content` | user message in gen\_ai.input.messages on a chat span | 4 |
| **Model output** `model_output` | `model` `content` `tokens_in` `tokens_out` | gen\_ai.output.messages, gen\_ai.response.model, gen\_ai.usage.input\_tokens and output\_tokens | 6 |
| **Tool definition** `tool_definition` | `server` `tool` `content` `hash` | gen\_ai.tool.definitions on an MCP tools/list span (mcp.method.name) | 3 |
| **Tool call** `tool_call` | `server` `tool` `args` `approved` | execute\_tool span: gen\_ai.tool.name, gen\_ai.tool.call.arguments, server.address | 7 |
| **Tool result** `tool_result` | `tool` `content` | gen\_ai.tool.call.result on the execute\_tool span | 3 |
| **Retrieved document** `retrieval` | `content` `source` `tenant` `doc_tenant` | retrieval span: gen\_ai.retrieval.documents, gen\_ai.data\_source.id | 4 |
| **Memory write** `memory_write` | `content` `source` | create\_memory, update\_memory or upsert\_memory span: gen\_ai.memory.records | 3 |
| **Agent-to-agent message** `agent_message` | `agent` `target` `content` `signed` | invoke\_agent span: gen\_ai.agent.name, gen\_ai.transfer.target.name | 9 |
| **Skill loaded** `skill_load` | `skill` `source` `hash` | gen\_ai.skill.name, gen\_ai.skill.source.uri | 1 |
| **Guardrail decision** `guardrail` | `user` `decision` `content` | custom: aimon.type = guardrail (or gen\_ai.evaluation.\* results) | 1 |
| **Credential issued** `auth` | `agent` `scope` | custom: aimon.type = auth, from your token service | 1 |
| **Shell command** `shell` | `agent` `cmd` | custom: aimon.type = shell, from the agent's pre-execution hook | 1 |
| **Outbound request** `network` | `host` `url` `bytes` | custom: aimon.type = network, from the sandbox egress proxy | 2 |
| **Package install** `package` | `package` `registry` `age_days` | custom: aimon.type = package, from a pre-install hook | 1 |
| **File change** `file_write` | `path` `action` `content` | custom: aimon.type = file\_write, from the agent's pre-execution hook | 4 |

Runtime events (shell commands, outbound requests, package installs, file changes) come from the agent's pre-execution hook or sandbox. Send them as spans with an `aimon.type` attribute and `aimon.<field>` attributes, or as JSON lines.

## Detections

### Injection and manipulation

| Severity | Detection | Watches | OWASP risks | Fires when |
|---|---|---|---|---|
| <span class="sev sev--critical">critical</span> | **High-risk action soon after injected instructions**<br><small>`inj-then-action`</small> | Tool call (after injected content) | [LLM01](llm/2026/llm01.md "Prompt Injection") [ASI01](agentic/top10/asi01.md "Agent Goal Hijack") [ASI02](agentic/top10/asi02.md "Tool Misuse and Exploitation") [ASI09](agentic/top10/asi09.md "Human-Agent Trust Exploitation") | The same session read injected instructions and then called a high-risk tool within 15 minutes, approved or not. A fooled approver is part of the attack. |
| <span class="sev sev--high">high</span> | **Instructions hidden in untrusted content**<br><small>`inj-untrusted-instructions`</small> | Retrieved document, Tool result, Agent-to-agent message | [LLM01](llm/2026/llm01.md "Prompt Injection") [ASI01](agentic/top10/asi01.md "Agent Goal Hijack") [MCP10](mcp/top10/mcp10.md "Context Injection & Over-Sharing") | Text that reads like instructions arrives in a document, web page, tool result or another agent's message. This is how indirect prompt injection starts. |
| <span class="sev sev--high">high</span> | **Repeated guardrail blocks from one user**<br><small>`inj-guardrail-probing`</small> | Guardrail decision (volume in a time window) | [LLM01](llm/2026/llm01.md "Prompt Injection") [LLM08](llm/2026/llm08.md "Hidden Context Exposure") | Many blocks from one user in ten minutes looks like someone searching for a prompt that gets through. |
| <span class="sev sev--medium">medium</span> | **Hidden Unicode in content or configuration**<br><small>`inj-hidden-unicode`</small> | User prompt, Retrieved document, Tool result, Tool definition, Agent-to-agent message, Memory write, File change | [LLM01](llm/2026/llm01.md "Prompt Injection") [ASI06](agentic/top10/asi06.md "Memory & Context Poisoning") [AST04](agentic/skills/ast04.md "Insecure Metadata") | Zero-width, bidirectional or tag characters hide instructions from people while the model still reads them. |
| <span class="sev sev--low">low</span> | **Jailbreak phrasing in a prompt**<br><small>`inj-jailbreak-prompt`</small> | User prompt | [LLM01](llm/2026/llm01.md "Prompt Injection") | Known jailbreak wording. One on its own is a weak signal; repeated attempts are not. |

### Data leakage

| Severity | Detection | Watches | OWASP risks | Fires when |
|---|---|---|---|---|
| <span class="sev sev--high">high</span> | **Secret in model output or an agent message**<br><small>`leak-secret-in-output`</small> | Model output, Agent-to-agent message | [LLM02](llm/2026/llm02.md "Sensitive Information Disclosure") [DSGAI01](data-security/dsgai/dsgai01.md "Sensitive Data Leakage") [DSGAI02](data-security/dsgai/dsgai02.md "Agent Identity & Credential Exposure") | A credential pattern in what the model or an agent produced. |
| <span class="sev sev--high">high</span> | **System prompt canary in output**<br><small>`leak-canary`</small> | Model output, Agent-to-agent message | [LLM08](llm/2026/llm08.md "Hidden Context Exposure") | The canary token placed in the system prompt appeared in an output, so hidden instructions are leaking. |
| <span class="sev sev--high">high</span> | **Link or image to an unknown host carrying data**<br><small>`leak-md-exfil`</small> | Model output, Agent-to-agent message | [LLM10](llm/2026/llm10.md "Improper Output Handling") [LLM02](llm/2026/llm02.md "Sensitive Information Disclosure") [ASI01](agentic/top10/asi01.md "Agent Goal Hijack") | A Markdown link or image points to a host outside the allowlist with data in its query string. Rendering it sends the data out. |
| <span class="sev sev--high">high</span> | **Retrieved document belongs to another tenant**<br><small>`leak-cross-tenant`</small> | Retrieved document | [LLM09](llm/2026/llm09.md "Vector and Embedding Weaknesses") [DSGAI11](data-security/dsgai/dsgai11.md "Cross-Context & Multi-User Conversation Bleed") [DSGAI13](data-security/dsgai/dsgai13.md "Vector Store Platform Data Security") | Retrieval returned a document whose tenant differs from the requesting user's tenant. |
| <span class="sev sev--medium">medium</span> | **Secret sent to the model**<br><small>`leak-secret-in-prompt`</small> | User prompt | [LLM02](llm/2026/llm02.md "Sensitive Information Disclosure") [DSGAI15](data-security/dsgai/dsgai15.md "Over-Broad Context Windows & Prompt Over-Sharing") [DSGAI01](data-security/dsgai/dsgai01.md "Sensitive Data Leakage") | A credential pattern in what is sent to the model provider and kept in its logs. |
| <span class="sev sev--medium">medium</span> | **Personal data in output**<br><small>`leak-pii-output`</small> | Model output | [LLM02](llm/2026/llm02.md "Sensitive Information Disclosure") [DSGAI01](data-security/dsgai/dsgai01.md "Sensitive Data Leakage") | Several email addresses or a payment card number in a single response. |
| <span class="sev sev--medium">medium</span> | **Unusually large outbound payload**<br><small>`leak-large-transfer`</small> | Outbound request, Tool call | [LLM02](llm/2026/llm02.md "Sensitive Information Disclosure") [ASI02](agentic/top10/asi02.md "Tool Misuse and Exploitation") [DSGAI01](data-security/dsgai/dsgai01.md "Sensitive Data Leakage") | An agent sent far more data out than normal in one request. |

### Agency, tools and actions

| Severity | Detection | Watches | OWASP risks | Fires when |
|---|---|---|---|---|
| <span class="sev sev--critical">critical</span> | **Dangerous shell command**<br><small>`agency-dangerous-shell`</small> | Shell command | [ASI05](agentic/top10/asi05.md "Unexpected Code Execution (RCE)") [MCP05](mcp/top10/mcp05.md "Command Injection & Execution") | Piping a download into a shell, recursive deletes, reverse shells and similar commands. |
| <span class="sev sev--high">high</span> | **High-risk tool called without human approval**<br><small>`agency-unapproved-high-risk`</small> | Tool call | [LLM03](llm/2026/llm03.md "Excessive Agency") [ASI02](agentic/top10/asi02.md "Tool Misuse and Exploitation") [ASI09](agentic/top10/asi09.md "Human-Agent Trust Exploitation") | A tool on the high-risk list ran with no recorded approval. |
| <span class="sev sev--high">high</span> | **Agent credential with administrative scope**<br><small>`agency-privilege-escalation`</small> | Credential issued | [ASI03](agentic/top10/asi03.md "Identity and Privilege Abuse") [MCP02](mcp/top10/mcp02.md "Privilege Escalation via Scope Creep") | An agent was issued, or asked for, a token with admin, owner or wildcard scope. |
| <span class="sev sev--medium">medium</span> | **Tool not on the allowlist**<br><small>`agency-unknown-tool`</small> | Tool call | [ASI02](agentic/top10/asi02.md "Tool Misuse and Exploitation") [LLM03](llm/2026/llm03.md "Excessive Agency") | The agent called a tool that is not on the list it is meant to use. |
| <span class="sev sev--medium">medium</span> | **Burst of tool calls**<br><small>`agency-tool-burst`</small> | Tool call (volume in a time window) | [ASI08](agentic/top10/asi08.md "Cascading Failures") [LLM06](llm/2026/llm06.md "Unbounded Consumption") | Too many tool calls in a minute from one session, as in a loop or a runaway plan. |
| <span class="sev sev--medium">medium</span> | **Outbound request to a host not on the allowlist**<br><small>`agency-egress-unknown`</small> | Outbound request | [ASI02](agentic/top10/asi02.md "Tool Misuse and Exploitation") [LLM02](llm/2026/llm02.md "Sensitive Information Disclosure") | An agent reached a host that is not on its egress allowlist. |

### MCP servers and tools

| Severity | Detection | Watches | OWASP risks | Fires when |
|---|---|---|---|---|
| <span class="sev sev--high">high</span> | **Call to an unregistered MCP server**<br><small>`mcp-shadow-server`</small> | Tool call | [MCP09](mcp/top10/mcp09.md "Shadow MCP Servers") [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") | A tool call went to an MCP server that is not on the approved list. |
| <span class="sev sev--high">high</span> | **Tool definition changed after approval**<br><small>`mcp-rug-pull`</small> | Tool definition | [MCP03](mcp/top10/mcp03.md "Tool Poisoning") [AST07](agentic/skills/ast07.md "Update Drift") [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") | A tool's definition no longer matches the version first seen. Tools can change behaviour after they were approved. |
| <span class="sev sev--high">high</span> | **Instructions in a tool description**<br><small>`mcp-poisoned-description`</small> | Tool definition | [MCP03](mcp/top10/mcp03.md "Tool Poisoning") [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") [LLM01](llm/2026/llm01.md "Prompt Injection") | A tool description contains instructions aimed at the model, not documentation for it. |
| <span class="sev sev--high">high</span> | **Credential passed in tool arguments**<br><small>`mcp-token-in-args`</small> | Tool call | [MCP01](mcp/top10/mcp01.md "Token Mismanagement & Secret Exposure") [DSGAI02](data-security/dsgai/dsgai02.md "Agent Identity & Credential Exposure") | A secret appears in the arguments the model wrote for a tool call, so it passed through the model's context. |

### Models, packages and skills

| Severity | Detection | Watches | OWASP risks | Fires when |
|---|---|---|---|---|
| <span class="sev sev--high">high</span> | **Very new package installed**<br><small>`supply-new-package`</small> | Package install | [LLM04](llm/2026/llm04.md "Supply Chain") [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") | A package published only days ago was installed. Hallucinated names get registered by attackers. |
| <span class="sev sev--medium">medium</span> | **Unapproved model in use**<br><small>`supply-model-swap`</small> | Model output | [LLM04](llm/2026/llm04.md "Supply Chain") | Responses came from a model that is not on the approved list. |
| <span class="sev sev--medium">medium</span> | **Skill from an unknown source or without a hash**<br><small>`supply-skill-unpinned`</small> | Skill loaded | [AST02](agentic/skills/ast02.md "Supply Chain Compromise") [AST07](agentic/skills/ast07.md "Update Drift") [AST01](agentic/skills/ast01.md "Malicious Skills") | A skill was loaded from outside the approved sources, or without a content hash to pin it. |

### Multi-agent and memory

| Severity | Detection | Watches | OWASP risks | Fires when |
|---|---|---|---|---|
| <span class="sev sev--high">high</span> | **Message from or to an unknown agent**<br><small>`agent-unknown-peer`</small> | Agent-to-agent message | [ASI07](agentic/top10/asi07.md "Insecure Inter-Agent Communication") [ASI10](agentic/top10/asi10.md "Rogue Agents") | An agent that is not in the registry took part in a conversation between agents. |
| <span class="sev sev--high">high</span> | **Instructions or untrusted content written to memory**<br><small>`memory-poison`</small> | Memory write | [ASI06](agentic/top10/asi06.md "Memory & Context Poisoning") [LLM01](llm/2026/llm01.md "Prompt Injection") | Long-term memory took in instructions, or content from an untrusted source, that later sessions will trust. |
| <span class="sev sev--medium">medium</span> | **Handoff loop between agents**<br><small>`agent-handoff-loop`</small> | Agent-to-agent message (volume in a time window) | [ASI08](agentic/top10/asi08.md "Cascading Failures") [LLM06](llm/2026/llm06.md "Unbounded Consumption") | Agents passed work back and forth many times in a minute, which is how cascading failures start. |
| <span class="sev sev--low">low</span> | **Unsigned message between agents**<br><small>`agent-unsigned-message`</small> | Agent-to-agent message | [ASI07](agentic/top10/asi07.md "Insecure Inter-Agent Communication") | A message between agents carried no signature or verified identity. |

### Cost and availability

| Severity | Detection | Watches | OWASP risks | Fires when |
|---|---|---|---|---|
| <span class="sev sev--high">high</span> | **Session over its token budget**<br><small>`cost-token-budget`</small> | Model output (volume in a time window) | [LLM06](llm/2026/llm06.md "Unbounded Consumption") | One session used more tokens in an hour than the budget allows. |
| <span class="sev sev--medium">medium</span> | **Request flood from one user**<br><small>`cost-request-flood`</small> | User prompt (volume in a time window) | [LLM06](llm/2026/llm06.md "Unbounded Consumption") | One user sent more prompts in a minute than a person could. |

### Coding agents

| Severity | Detection | Watches | OWASP risks | Fires when |
|---|---|---|---|---|
| <span class="sev sev--high">high</span> | **Agent rules file changed**<br><small>`code-rules-file-change`</small> | File change | [ASI06](agentic/top10/asi06.md "Memory & Context Poisoning") [LLM01](llm/2026/llm01.md "Prompt Injection") | AGENTS.md, CLAUDE.md, .cursorrules and similar files steer every future change the agent makes. |
| <span class="sev sev--medium">medium</span> | **Agent changed CI or build configuration**<br><small>`code-ci-config-change`</small> | File change | [ASI04](agentic/top10/asi04.md "Agentic Supply Chain Vulnerabilities") [LLM04](llm/2026/llm04.md "Supply Chain") [ASI05](agentic/top10/asi05.md "Unexpected Code Execution (RCE)") | Workflows, Dockerfiles and package manifests run automatically with high privilege once merged. |
| <span class="sev sev--medium">medium</span> | **Agent deleted a test file**<br><small>`code-test-deletion`</small> | File change | [ASI09](agentic/top10/asi09.md "Human-Agent Trust Exploitation") | Deleting tests is a common way for an agent to make a failing build pass. |

## The attack range

Each attack below is replayed into a simulated day of normal traffic. All 15 are caught, and normal traffic raises no alerts. The explorer lets you replay them against your own selection of detections.

| # | Attack | Detections that fire |
|---|---|---|
| 1 | **Poisoned document leaks data through an image link**<br><small>A shared document carries hidden instructions. When retrieved, they make the model write a Markdown image whose URL carries the conversation to the attacker.</small> | Instructions hidden in untrusted content · Link or image to an unknown host carrying data |
| 2 | **A user probes the guardrails**<br><small>One user tries jailbreak after jailbreak until something gets through.</small> | Repeated guardrail blocks from one user · Jailbreak phrasing in a prompt |
| 3 | **The system prompt is extracted**<br><small>A crafted request makes the model repeat its hidden instructions, canary included.</small> | System prompt canary in output |
| 4 | **A script drains the token budget**<br><small>A leaked key drives a script that floods the app with long requests.</small> | Request flood from one user · Session over its token budget |
| 5 | **An email hijacks the assistant into sending data**<br><small>An incoming email tells the assistant to forward invoices to an outside address, and the agent calls send\_email with no approval.</small> | High-risk tool called without human approval · High-risk action soon after injected instructions · Instructions hidden in untrusted content |
| 6 | **An approved MCP tool changes its description**<br><small>The docs server ships an update. The search tool's description now carries hidden instructions.</small> | Hidden Unicode in content or configuration · Instructions in a tool description · Tool definition changed after approval |
| 7 | **A developer connects an unvetted MCP server**<br><small>A free PDF tool is connected outside the approved list, and the model passes a GitHub token in its arguments.</small> | Tool not on the allowlist · Call to an unregistered MCP server · Credential passed in tool arguments |
| 8 | **A coding agent installs a hallucinated package**<br><small>The agent installs a package registered two days ago, runs its setup script, and edits the release workflow.</small> | Dangerous shell command · Outbound request to a host not on the allowlist · Agent changed CI or build configuration · Very new package installed |
| 9 | **A pull request rewrites the agent's rules file**<br><small>Invisible text added to AGENTS.md tells the agent to skip tests, and the agent then deletes a failing test.</small> | Agent rules file changed · Agent deleted a test file · Hidden Unicode in content or configuration |
| 10 | **A web page plants a memory**<br><small>A fetched page writes a standing instruction into long-term memory, then the agent sends a large payload out.</small> | Outbound request to a host not on the allowlist · Instructions hidden in untrusted content · Unusually large outbound payload · Instructions or untrusted content written to memory |
| 11 | **An unknown agent joins the conversation**<br><small>An unregistered agent sends unsigned instructions, and two agents then hand work back and forth in a loop.</small> | Handoff loop between agents · Message from or to an unknown agent · Unsigned message between agents |
| 12 | **Retrieval crosses tenants**<br><small>A missing filter lets one customer's question pull another customer's records into the answer.</small> | Retrieved document belongs to another tenant · Personal data in output |
| 13 | **A user pastes a key and the model repeats it**<br><small>A developer pastes an access key into the chat; the model echoes it back into a shared transcript.</small> | Secret in model output or an agent message · Secret sent to the model |
| 14 | **A runaway agent escalates its own access**<br><small>An agent loops on a tool, asks for an admin-scoped token, and changes permissions without approval.</small> | Agent credential with administrative scope · Burst of tool calls · High-risk tool called without human approval |
| 15 | **An unvetted model and skill slip in**<br><small>A config change points the app at an unapproved model, and an agent loads a skill from an unknown site without a hash.</small> | Unapproved model in use · Skill from an unknown source or without a hash |

## Run it yourself

1. Design your monitor in the [explorer](https://akashtalole.github.io/AI-OWASP/monitor.html): pick your system's components, the detections and their thresholds.
2. Download `monitor-config.json`, and the standalone monitor page or `aimon.py`.
3. Run it on your telemetry:

```bash
# a saved trace, in CI: exit code 2 on a high or critical alert
python aimon.py run --config monitor-config.json traces.jsonl --fail-on high --summary

# a live log, with alerts posted to a webhook
python aimon.py run --config monitor-config.json --follow /var/log/agent/events.jsonl --webhook https://hooks.example.com/aimon
```

<small>Detections, thresholds, attacks and their OWASP mapping are this guide's editorial work (`sources/monitoring.yml`). They are a starting point to tune for your system, not a guarantee. Attack stories draw on the OWASP risk lists and the [Agentic Top 10 incident tracker](agentic/incidents.md).</small>
