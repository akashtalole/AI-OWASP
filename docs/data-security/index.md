---
title: AI Data Security
description: Data-centric risks across training, RAG, memory, telemetry and agent pipelines - and how to control them.
---

# :material-database-lock-outline: AI Data Security

<p class="lead" style="--accent:#1c7ed6">Data-centric risks across training, RAG, memory, telemetry and agent pipelines - and how to control them.</p>

<div class="grid cards" markdown>

-   :material-database-lock-outline:{ .lg .middle } __[OWASP GenAI Data Security Risks & Mitigations 2026](dsgai/index.md)__

    ---

    Top 10 list · v1.0 · 2026-03-17 · 103 pages · 21 risks

    DSGAI01, DSGAI02, DSGAI03 …

-   :material-database-lock-outline:{ .lg .middle } __[GenAI Data Security Best Practices v2 - Part 1](data-security-bp-v2-part1.md)__

    ---

    Guide · v2.0 · 2026-11-02 · 45 pages · 5 chapters

    This chapter is repeated at the front of every part of the series. If you have already read it in another part, skip to the part's first chapter.

-   :material-database-lock-outline:{ .lg .middle } __[GenAI Data Security Best Practices v2 - Part 2](data-security-bp-v2-part2.md)__

    ---

    Guide · v2.0 · 2026-11-16 · 54 pages · 2 chapters

    This chapter is repeated at the front of every part of the series. If you have already read it in another part, skip to the part's first chapter.

-   :material-database-lock-outline:{ .lg .middle } __[GenAI Data Security Best Practices v2 - Part 3](data-security-bp-v2-part3.md)__

    ---

    Guide · v2.0 · 2026-11-24 · 63 pages · 4 chapters

    This chapter is repeated at the front of every part of the series. If you have already read it in another part, skip to the part's first chapter.

-   :material-database-lock-outline:{ .lg .middle } __[LLM and Gen AI Data Security Best Practices (2025)](data-security-bp-v1.md)__

    ---

    Guide · v1.0 · 2025-02-13 · 62 pages · 9 chapters

    This document addresses three critical roles in the secure deployment and management of data security in Large Language Models (LLMs):

</div>

## Data security across the GenAI pipeline

```mermaid
flowchart LR
  A["Collection and<br/>classification"] --> B["Training and<br/>fine-tuning"] --> C["RAG, vector stores<br/>and memory"] --> D["Inference,<br/>prompts and outputs"] --> E["Agents, tools<br/>and telemetry"]
  A -.- G["Governance, lifecycle<br/>and compliance"]
  E -.- G
```
