---
title: MCP Security
description: Securing Model Context Protocol servers you build and third-party MCP servers you connect to.
---

# :material-connection: MCP Security

<p class="lead" style="--accent:#0ca678">Securing Model Context Protocol servers you build and third-party MCP servers you connect to.</p>

<div class="grid cards" markdown>

-   :material-connection:{ .lg .middle } __[OWASP MCP Top 10 (2025)](top10/index.md)__

    ---

    Top 10 list · v0.1 beta · 2025-11-21 · web project · 10 risks

    MCP01, MCP02, MCP03 …

-   :material-connection:{ .lg .middle } __[A Practical Guide for Secure MCP Server Development](mcp-secure-server-dev.md)__

    ---

    Guide · v1.0 · 2026-02-16 · 17 pages · 11 chapters

    Organizations need to secure their MCP servers to safeguard AI integrations. These servers act as bridges between AI assistants and external tools or data sources, so any security…

-   :material-connection:{ .lg .middle } __[Cheat Sheet: A Practical Guide for Securely Using Third-Party MCP Servers](mcp-third-party-cheatsheet.md)__

    ---

    Guide · v1.0 · 2025-11-04 · 16 pages · 5 chapters

    This cheat sheet is intended for companies and developers who plan to use a third-party MCP, meaning one that was not developed within their own organization. It isn't a cheat…

</div>

## Where MCP risk lives

```mermaid
flowchart LR
  U(["User"]) --> H["MCP host / client<br/>(IDE, assistant, agent)"]
  H -- "JSON-RPC (STDIO or Streamable HTTP)" --> S["MCP server"]
  S --> T["Tools"] & R["Resources"] & P["Prompts"]
  T --> X[("Downstream APIs,<br/>data and systems")]
  subgraph build ["You build it: Secure MCP Server Development"]
    S
    T
    R
    P
  end
  subgraph use ["You connect to it: Using Third-Party MCP Servers"]
    H
  end
  style build fill:#e6fcf5,stroke:#0ca678
  style use fill:#fff9db,stroke:#f08c00
```
