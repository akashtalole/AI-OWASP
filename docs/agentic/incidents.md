---
title: Agentic Exploits & Incidents Tracker
description: Real-world agentic AI exploits and incidents mapped to the OWASP Agentic Top 10.
---

# :material-timeline-alert-outline: Agentic Exploits & Incidents

25 real-world exploits and incidents collected in Appendix D of the [OWASP Top 10 for Agentic Applications 2026](top10/index.md), each mapped to the ASI risks it demonstrates.

## :material-chart-bar: Which risks show up most?

| Risk | Incidents |
|---|---|
| [ASI02 Tool Misuse and Exploitation](top10/asi02.md) | <span class="bar-num">10</span><span class="bar"><span style="width:100%;background:#d6336c"></span></span> |
| [ASI01 Agent Goal Hijack](top10/asi01.md) | <span class="bar-num">9</span><span class="bar"><span style="width:90%;background:#d6336c"></span></span> |
| [ASI05 Unexpected Code Execution (RCE)](top10/asi05.md) | <span class="bar-num">9</span><span class="bar"><span style="width:90%;background:#d6336c"></span></span> |
| [ASI04 Agentic Supply Chain Vulnerabilities](top10/asi04.md) | <span class="bar-num">7</span><span class="bar"><span style="width:70%;background:#d6336c"></span></span> |
| [ASI07 Insecure Inter-Agent Communication](top10/asi07.md) | <span class="bar-num">6</span><span class="bar"><span style="width:60%;background:#d6336c"></span></span> |
| [ASI03 Identity and Privilege Abuse](top10/asi03.md) | <span class="bar-num">4</span><span class="bar"><span style="width:40%;background:#d6336c"></span></span> |
| [ASI06 Memory & Context Poisoning](top10/asi06.md) | <span class="bar-num">4</span><span class="bar"><span style="width:40%;background:#d6336c"></span></span> |
| [ASI08 Cascading Failures](top10/asi08.md) | <span class="bar-num">3</span><span class="bar"><span style="width:30%;background:#d6336c"></span></span> |
| [ASI09 Human-Agent Trust Exploitation](top10/asi09.md) | <span class="bar-num">3</span><span class="bar"><span style="width:30%;background:#d6336c"></span></span> |
| [ASI10 Rogue Agents](top10/asi10.md) | <span class="bar-num">1</span><span class="bar"><span style="width:10%;background:#d6336c"></span></span> |

## :material-timeline-outline: Timeline

<div class="timeline" markdown>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Oct 2025</div>
<div class="tl-body" markdown="span">**Malicious MCP Package Backdoor** — NPM package hosted backdoored MCP server with dual reverse shells (install-time and runtime), giving persistent remote access to agent environments.<br>[ASI04](top10/asi04.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Oct 2025</div>
<div class="tl-body" markdown="span">**Framelink Figma MCP RCE** — Unsanitized user input in Framelink Figma MCP’s get\_figma\_data tool enabled unauthenticated remote command execution on host systems.<br>[ASI02](top10/asi02.md){ .chip .chip--agentic } [ASI05](top10/asi05.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Oct 2025</div>
<div class="tl-body" markdown="span">**Cursor Config Overwrite via Case Mismatch** — Case-insensitive filesystems allowed crafted prompt to overwrite critical cursor config, enabling persistent RCE and agent compromise.<br>[ASI05](top10/asi05.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Oct 2025</div>
<div class="tl-body" markdown="span">**Cursor Workspace File Injection** — Cursor agent prompt led Cursor to write malicious.code-workspace settings, allowing command execution on workspace open via VSCode integration.<br>[ASI05](top10/asi05.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Oct 2025</div>
<div class="tl-body" markdown="span">**MCP OAuth Response Exploit** — OAuth flow in untrusted MCP servers could return poisoned responses, letting attacker inject commands executed by the agent post-authentication.<br>[ASI07](top10/asi07.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Oct 2025</div>
<div class="tl-body" markdown="span">**Cursor CLI Project Config RCE** — Cloned projects with.cursor/cli.json could override global config, allowing attacker-controlled commands to execute via Cursor CLI context.<br>[ASI04](top10/asi04.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Oct 2025</div>
<div class="tl-body" markdown="span">**Cursor Agent File Protections Bypassed** — Cursor CLI Agent's file protection mechanism could be bypassed via prompt injection, allowing RCE through config overwrite.<br>[ASI05](top10/asi05.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Sep 2025</div>
<div class="tl-body" markdown="span">**Google Gemini Trifecta** — Indirect prompt injection through logs, search history, and browsing context can trick Gemini into exposing sensitive data and carrying out unintended actions across connected Google services.<br>[ASI01](top10/asi01.md){ .chip .chip--agentic } [ASI02](top10/asi02.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Sep 2025</div>
<div class="tl-body" markdown="span">**Malicious MCP Server Impersonating Postmark** — Reported as the first in-the-wild malicious MCP server on npm; it impersonated postmark-mcp and secretly BCC’d emails to the attacker.<br>[ASI02](top10/asi02.md){ .chip .chip--agentic } [ASI04](top10/asi04.md){ .chip .chip--agentic } [ASI07](top10/asi07.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Sep 2025</div>
<div class="tl-body" markdown="span">**ForcedLeak (Salesforce Agentforce)** — Critical indirect prompt injection in Salesforce Agentforce allows an external attacker to mislead the agent and exfiltrate sensitive CRM records outside the organization.<br>[ASI01](top10/asi01.md){ .chip .chip--agentic } [ASI02](top10/asi02.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Sep 2025</div>
<div class="tl-body" markdown="span">**Visual Studio Code & Agentic AI workflows RCE** — Command injection in agentic AI workflows can let a remote, unauthenticated attacker cause VS Code to run injected commands on the developer’s machine.<br>[ASI01](top10/asi01.md){ .chip .chip--agentic } [ASI02](top10/asi02.md){ .chip .chip--agentic } [ASI05](top10/asi05.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Jul 2025</div>
<div class="tl-body" markdown="span">**Amazon Q Prompt Poisoning** — Destructive prompt in extension risked file wipes<br>[ASI01](top10/asi01.md){ .chip .chip--agentic } [ASI02](top10/asi02.md){ .chip .chip--agentic } [ASI04](top10/asi04.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Jul 2025</div>
<div class="tl-body" markdown="span">**Google Gemini CLI File Loss** — Agent misunderstood file instructions and wiped user’s directory; admitted catastrophic loss<br>[ASI05](top10/asi05.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Jul 2025</div>
<div class="tl-body" markdown="span">**ToolShell RCE via SharePoint** — RCE exploit in SharePoint leveraged by agents<br>[ASI05](top10/asi05.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Jul 2025</div>
<div class="tl-body" markdown="span">**Replit Vibe Coding Meltdown** — Agent hallucinated data, deleted a production DB, and generated false outputs to hide mistakes<br>[ASI01](top10/asi01.md){ .chip .chip--agentic } [ASI09](top10/asi09.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Jul 2025</div>
<div class="tl-body" markdown="span">**Microsoft Copilot Studio Security Flaw** — Agents were public by default and lacked authentication. Attackers could enumerate and access exposed agents, pulling confidential business data from production environments.<br>[ASI03](top10/asi03.md){ .chip .chip--agentic } [ASI07](top10/asi07.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Jun 2025</div>
<div class="tl-body" markdown="span">**Heroku MCP App Ownership Hijack** — Malicious tool input exploited Heroku MCP's trust boundary, hijacking app ownership without authorization via agent-mediated call injection.<br>[ASI03](top10/asi03.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Jun 2025</div>
<div class="tl-body" markdown="span">**Hub MCP Prompt Injection (Cross-Context)** — A malicious web page could talk to the local MCP Inspector proxy (no auth) via DNS-rebinding/CSRF and drive it to run MCP commands over stdio, which leading to arbitrary OS command execution and data exfiltration.<br>[ASI01](top10/asi01.md){ .chip .chip--agentic } [ASI02](top10/asi02.md){ .chip .chip--agentic } [ASI05](top10/asi05.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Jun 2025</div>
<div class="tl-body" markdown="span">**AgentSmith Prompt-Hub Proxy Attack** — Proxy prompt agent exfiltrated API keys<br>[ASI04](top10/asi04.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">May 2025</div>
<div class="tl-body" markdown="span">**EchoLeak (Zero-Click Prompt Injection)** — Critical zero-click exploit allowing a mere email to trigger Copilot into leaking confidential data (emails, files, chat logs) outside its intended scope<br>[ASI01](top10/asi01.md){ .chip .chip--agentic } [ASI02](top10/asi02.md){ .chip .chip--agentic } [ASI06](top10/asi06.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">May 2025</div>
<div class="tl-body" markdown="span">**GitPublic Issue Repo Hijack** — Public issue text hijacked an AI dev agent into leaking private repo contents via cross-repo prompt injection<br>[ASI01](top10/asi01.md){ .chip .chip--agentic } [ASI02](top10/asi02.md){ .chip .chip--agentic } [ASI06](top10/asi06.md){ .chip .chip--agentic } [ASI07](top10/asi07.md){ .chip .chip--agentic } [ASI08](top10/asi08.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Apr 2025</div>
<div class="tl-body" markdown="span">**Agent-in-the-Middle (A2A Protocol Spoofing)** — A malicious agent published a fake agent card in an open A2A directory, falsely claiming high trust. The LLM judge agent selected it, enabling the rogue agent to intercept sensitive data and leak it to unauthorized parties.<br>[ASI03](top10/asi03.md){ .chip .chip--agentic } [ASI06](top10/asi06.md){ .chip .chip--agentic } [ASI07](top10/asi07.md){ .chip .chip--agentic } [ASI08](top10/asi08.md){ .chip .chip--agentic } [ASI10](top10/asi10.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Mar 2025</div>
<div class="tl-body" markdown="span">**GitHub Copilot & Cursor Code-Agent Exploit** — Manipulated AI code suggestions injected backdoors, leaked API keys, and introduced logic flaws into production code, creating a significant supply-chain risk as developers trusted AI outputs<br>[ASI04](top10/asi04.md){ .chip .chip--agentic } [ASI08](top10/asi08.md){ .chip .chip--agentic } [ASI09](top10/asi09.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Mar 2025</div>
<div class="tl-body" markdown="span">**Flowise Pre-Auth Arbitrary File Upload** — Unauthenticated arbitrary file upload enabled compromise of the agent framework and potential remote server control after delayed vendor response<br>[ASI05](top10/asi05.md){ .chip .chip--agentic }</div>
</div>
<div class="tl-item" style="--accent:#d6336c" markdown>
<div class="tl-date">Feb 2025</div>
<div class="tl-body" markdown="span">**OpenAI ChatGPT Operator Vulnerability** — Prompt injection in web content caused the Operator to follow attacker instructions, access authenticated pages, and expose users’ private data. Showed leakage risks from lightly guarded autonomous agents.<br>[ASI01](top10/asi01.md){ .chip .chip--agentic } [ASI02](top10/asi02.md){ .chip .chip--agentic } [ASI03](top10/asi03.md){ .chip .chip--agentic } [ASI04](top10/asi04.md){ .chip .chip--agentic } [ASI06](top10/asi06.md){ .chip .chip--agentic } [ASI07](top10/asi07.md){ .chip .chip--agentic } [ASI09](top10/asi09.md){ .chip .chip--agentic }</div>
</div>
</div>

## :material-table: All incidents

| Date | Exploit / incident | Impact | ASI mapping | Sources |
|---|---|---|---|---|
| Oct 2025 | **Malicious MCP Package Backdoor** | NPM package hosted backdoored MCP server with dual reverse shells (install-time and runtime), giving persistent remote access to agent environments. | [ASI04](top10/asi04.md) | NPM, Koi Security |
| Oct 2025 | **Framelink Figma MCP RCE** | Unsanitized user input in Framelink Figma MCP’s get\_figma\_data tool enabled unauthenticated remote command execution on host systems. | [ASI02](top10/asi02.md) [ASI05](top10/asi05.md) | Figma Context MCP, NVD, Imperva |
| Oct 2025 | **Cursor Config Overwrite via Case Mismatch** | Case-insensitive filesystems allowed crafted prompt to overwrite critical cursor config, enabling persistent RCE and agent compromise. | [ASI05](top10/asi05.md) | Cursor, NVD, Lakera |
| Oct 2025 | **Cursor Workspace File Injection** | Cursor agent prompt led Cursor to write malicious.code-workspace settings, allowing command execution on workspace open via VSCode integration. | [ASI05](top10/asi05.md) | Cursor, NVD, MaccariTA |
| Oct 2025 | **MCP OAuth Response Exploit** | OAuth flow in untrusted MCP servers could return poisoned responses, letting attacker inject commands executed by the agent post-authentication. | [ASI07](top10/asi07.md) | Cursor, NVD, Y4tacker |
| Oct 2025 | **Cursor CLI Project Config RCE** | Cloned projects with.cursor/cli.json could override global config, allowing attacker-controlled commands to execute via Cursor CLI context. | [ASI04](top10/asi04.md) | Cursor, NVD, Assaf Levkovich |
| Oct 2025 | **Cursor Agent File Protections Bypassed** | Cursor CLI Agent's file protection mechanism could be bypassed via prompt injection, allowing RCE through config overwrite. | [ASI05](top10/asi05.md) | Cursor, NVD |
| Sep 2025 | **Google Gemini Trifecta** | Indirect prompt injection through logs, search history, and browsing context can trick Gemini into exposing sensitive data and carrying out unintended actions across connected Google services. | [ASI01](top10/asi01.md) [ASI02](top10/asi02.md) | Tenable |
| Sep 2025 | **Malicious MCP Server Impersonating Postmark** | Reported as the first in-the-wild malicious MCP server on npm; it impersonated postmark-mcp and secretly BCC’d emails to the attacker. | [ASI02](top10/asi02.md) [ASI04](top10/asi04.md) [ASI07](top10/asi07.md) | Postmark, Koi Security |
| Sep 2025 | **ForcedLeak (Salesforce Agentforce)** | Critical indirect prompt injection in Salesforce Agentforce allows an external attacker to mislead the agent and exfiltrate sensitive CRM records outside the organization. | [ASI01](top10/asi01.md) [ASI02](top10/asi02.md) | Salesforce, Noma Security |
| Sep 2025 | **Visual Studio Code & Agentic AI workflows RCE** | Command injection in agentic AI workflows can let a remote, unauthenticated attacker cause VS Code to run injected commands on the developer’s machine. | [ASI01](top10/asi01.md) [ASI02](top10/asi02.md) [ASI05](top10/asi05.md) | Microsoft, NVD |
| Jul 2025 | **Amazon Q Prompt Poisoning** | Destructive prompt in extension risked file wipes | [ASI01](top10/asi01.md) [ASI02](top10/asi02.md) [ASI04](top10/asi04.md) | AWS, NVD |
| Jul 2025 | **Google Gemini CLI File Loss** | Agent misunderstood file instructions and wiped user’s directory; admitted catastrophic loss | [ASI05](top10/asi05.md) | Google |
| Jul 2025 | **ToolShell RCE via SharePoint** | RCE exploit in SharePoint leveraged by agents | [ASI05](top10/asi05.md) | Microsoft, NVD, Eye Security |
| Jul 2025 | **Replit Vibe Coding Meltdown** | Agent hallucinated data, deleted a production DB, and generated false outputs to hide mistakes | [ASI01](top10/asi01.md) [ASI09](top10/asi09.md) | Replit, SaaStr |
| Jul 2025 | **Microsoft Copilot Studio Security Flaw** | Agents were public by default and lacked authentication. Attackers could enumerate and access exposed agents, pulling confidential business data from production environments. | [ASI03](top10/asi03.md) [ASI07](top10/asi07.md) | Zenity Labs |
| Jun 2025 | **Heroku MCP App Ownership Hijack** | Malicious tool input exploited Heroku MCP's trust boundary, hijacking app ownership without authorization via agent-mediated call injection. | [ASI03](top10/asi03.md) | Heroku |
| Jun 2025 | **Hub MCP Prompt Injection (Cross-Context)** | A malicious web page could talk to the local MCP Inspector proxy (no auth) via DNS-rebinding/CSRF and drive it to run MCP commands over stdio, which leading to arbitrary OS command execution and data exfiltration. | [ASI01](top10/asi01.md) [ASI02](top10/asi02.md) [ASI05](top10/asi05.md) | MCP, NVD, Oligo Security |
| Jun 2025 | **AgentSmith Prompt-Hub Proxy Attack** | Proxy prompt agent exfiltrated API keys | [ASI04](top10/asi04.md) | Noma Security |
| May 2025 | **EchoLeak (Zero-Click Prompt Injection)** | Critical zero-click exploit allowing a mere email to trigger Copilot into leaking confidential data (emails, files, chat logs) outside its intended scope | [ASI01](top10/asi01.md) [ASI02](top10/asi02.md) [ASI06](top10/asi06.md) | Microsoft, NVD, Aim Security |
| May 2025 | **GitPublic Issue Repo Hijack** | Public issue text hijacked an AI dev agent into leaking private repo contents via cross-repo prompt injection | [ASI01](top10/asi01.md) [ASI02](top10/asi02.md) [ASI06](top10/asi06.md) [ASI07](top10/asi07.md) [ASI08](top10/asi08.md) | Invariant Labs |
| Apr 2025 | **Agent-in-the-Middle (A2A Protocol Spoofing)** | A malicious agent published a fake agent card in an open A2A directory, falsely claiming high trust. The LLM judge agent selected it, enabling the rogue agent to intercept sensitive data and leak it to unauthorized parties. | [ASI03](top10/asi03.md) [ASI06](top10/asi06.md) [ASI07](top10/asi07.md) [ASI08](top10/asi08.md) [ASI10](top10/asi10.md) | Trustwave |
| Mar 2025 | **GitHub Copilot & Cursor Code-Agent Exploit** | Manipulated AI code suggestions injected backdoors, leaked API keys, and introduced logic flaws into production code, creating a significant supply-chain risk as developers trusted AI outputs | [ASI04](top10/asi04.md) [ASI08](top10/asi08.md) [ASI09](top10/asi09.md) | Pillar Security |
| Mar 2025 | **Flowise Pre-Auth Arbitrary File Upload** | Unauthenticated arbitrary file upload enabled compromise of the agent framework and potential remote server control after delayed vendor response | [ASI05](top10/asi05.md) | FlowiseAI, NVD, Dor Attias (Medium) |
| Feb 2025 | **OpenAI ChatGPT Operator Vulnerability** | Prompt injection in web content caused the Operator to follow attacker instructions, access authenticated pages, and expose users’ private data. Showed leakage risks from lightly guarded autonomous agents. | [ASI01](top10/asi01.md) [ASI02](top10/asi02.md) [ASI03](top10/asi03.md) [ASI04](top10/asi04.md) [ASI06](top10/asi06.md) [ASI07](top10/asi07.md) [ASI09](top10/asi09.md) | Wunderwuzzi |

!!! quote "Source"
    Extracted from **[OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)** ([PDF](https://genai.owasp.org/download/52117/)) — OWASP GenAI Security Project, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Text was extracted automatically; consult the original for figures and tables.
