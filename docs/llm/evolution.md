---
title: How the LLM Top 10 evolved (2023 → 2025 → 2026)
description: Rank moves, renames and merges across three editions of the OWASP Top 10 for LLM Applications.
---

# :material-transit-connection-variant: How the LLM Top 10 evolved

Three editions, side by side. Solid arrows carry an entry forward, thick arrows mark an entry whose scope was expanded, dotted arrows show a 2023 entry that was folded into a broader 2025 entry. Every link cites the report text that states it.

```mermaid
flowchart LR
  subgraph Y2023["2023"]
    direction TB
    LLM01_2023["01 Prompt Injection"]
    LLM02_2023["02 Insecure Output Handling"]
    LLM03_2023["03 Training Data Poisoning"]
    LLM04_2023["04 Model Denial of Service"]
    LLM05_2023["05 Supply Chain Vulnerabilities"]
    LLM06_2023["06 Sensitive Information Disclosure"]
    LLM07_2023["07 Insecure Plugin Design"]
    LLM08_2023["08 Excessive Agency"]
    LLM09_2023["09 Overreliance"]
    LLM10_2023["10 Model Theft"]
  end
  subgraph Y2025["2025"]
    direction TB
    LLM01_2025["01 Prompt Injection"]
    LLM02_2025["02 Sensitive Information Disclosure"]
    LLM03_2025["03 Supply Chain"]
    LLM04_2025["04 Data and Model Poisoning"]
    LLM05_2025["05 Improper Output Handling"]
    LLM06_2025["06 Excessive Agency"]
    LLM07_2025["07 System Prompt Leakage"]
    LLM08_2025["08 Vector and Embedding Weaknesses"]
    LLM09_2025["09 Misinformation"]
    LLM10_2025["10 Unbounded Consumption"]
  end
  subgraph Y2026["2026"]
    direction TB
    LLM01_2026["01 Prompt Injection"]
    LLM02_2026["02 Sensitive Information Disclosure"]
    LLM03_2026["03 Excessive Agency"]
    LLM04_2026["04 Supply Chain"]
    LLM05_2026["05 Data and Model Poisoning"]
    LLM06_2026["06 Unbounded Consumption"]
    LLM07_2026["07 Misinformation"]
    LLM08_2026["08 Hidden Context Exposure"]
    LLM09_2026["09 Vector and Embedding Weaknesses"]
    LLM10_2026["10 Improper Output Handling"]
  end
  LLM01_2023 --> LLM01_2025
  LLM02_2023 --> LLM05_2025
  LLM03_2023 ==> LLM04_2025
  LLM04_2023 ==> LLM10_2025
  LLM05_2023 --> LLM03_2025
  LLM06_2023 --> LLM02_2025
  LLM07_2023 -.-> LLM06_2025
  LLM08_2023 --> LLM06_2025
  LLM09_2023 -.-> LLM09_2025
  LLM10_2023 -.-> LLM10_2025
  LLM01_2025 --> LLM01_2026
  LLM02_2025 --> LLM02_2026
  LLM03_2025 --> LLM04_2026
  LLM04_2025 ==> LLM05_2026
  LLM05_2025 ==> LLM10_2026
  LLM06_2025 --> LLM03_2026
  LLM07_2025 --> LLM08_2026
  LLM08_2025 --> LLM09_2026
  LLM09_2025 --> LLM07_2026
  LLM10_2025 --> LLM06_2026
  style LLM07_2025 fill:#ebfbee,stroke:#2f9e44
  style LLM08_2025 fill:#ebfbee,stroke:#2f9e44
```

## Edition-to-edition changes

| From | To | Change | Evidence |
|---|---|---|---|
| [LLM01:2023 Prompt Injection](2023/llm01.md) | [LLM01:2025 Prompt Injection](2025/llm01.md) | carried over | same title |
| [LLM02:2023 Insecure Output Handling](2023/llm02.md) | [LLM05:2025 Improper Output Handling](2025/llm05.md) | renamed | Insecure Output Handling -&gt; Improper Output Handling |
| [LLM03:2023 Training Data Poisoning](2023/llm03.md) | [LLM04:2025 Data and Model Poisoning](2025/llm04.md) | expanded | Training Data Poisoning broadened to Data and Model Poisoning |
| [LLM04:2023 Model Denial of Service](2023/llm04.md) | [LLM10:2025 Unbounded Consumption](2025/llm10.md) | expanded | 2025 letter: Unbounded Consumption expands on what was previously Denial of Service |
| [LLM05:2023 Supply Chain Vulnerabilities](2023/llm05.md) | [LLM03:2025 Supply Chain](2025/llm03.md) | carried over | same title |
| [LLM06:2023 Sensitive Information Disclosure](2023/llm06.md) | [LLM02:2025 Sensitive Information Disclosure](2025/llm02.md) | carried over | same title |
| [LLM07:2023 Insecure Plugin Design](2023/llm07.md) | [LLM06:2025 Excessive Agency](2025/llm06.md) | folded into | Plugins/extensions are covered by Excessive Agency in 2025 |
| [LLM08:2023 Excessive Agency](2023/llm08.md) | [LLM06:2025 Excessive Agency](2025/llm06.md) | carried over | same title |
| [LLM09:2023 Overreliance](2023/llm09.md) | [LLM09:2025 Misinformation](2025/llm09.md) | folded into | Overreliance is discussed inside Misinformation in 2025 |
| [LLM10:2023 Model Theft](2023/llm10.md) | [LLM10:2025 Unbounded Consumption](2025/llm10.md) | folded into | Model extraction / theft appears under Unbounded Consumption in 2025 |
| — | [LLM07:2025 System Prompt Leakage](2025/llm07.md) | new | 2025 letter: System Prompt Leakage added |
| — | [LLM08:2025 Vector and Embedding Weaknesses](2025/llm08.md) | new | 2025 letter: Vector and Embeddings entry added for RAG |
| [LLM01:2025 Prompt Injection](2025/llm01.md) | [LLM01:2026 Prompt Injection](2026/llm01.md) | carried over | same title |
| [LLM02:2025 Sensitive Information Disclosure](2025/llm02.md) | [LLM02:2026 Sensitive Information Disclosure](2026/llm02.md) | carried over | same title |
| [LLM03:2025 Supply Chain](2025/llm03.md) | [LLM04:2026 Supply Chain](2026/llm04.md) | carried over | same title |
| [LLM04:2025 Data and Model Poisoning](2025/llm04.md) | [LLM05:2026 Data and Model Poisoning](2026/llm05.md) | expanded | 2026 letter: now absorbs fine-tuning subversion |
| [LLM05:2025 Improper Output Handling](2025/llm05.md) | [LLM10:2026 Improper Output Handling](2026/llm10.md) | expanded | 2026 letter: fell from fifth to tenth; now spans insecure generated code |
| [LLM06:2025 Excessive Agency](2025/llm06.md) | [LLM03:2026 Excessive Agency](2026/llm03.md) | carried over | 2026 letter: climbed to third, the most consequential move |
| [LLM07:2025 System Prompt Leakage](2025/llm07.md) | [LLM08:2026 Hidden Context Exposure](2026/llm08.md) | renamed | 2026 letter: System Prompt Leakage is now Hidden Context Exposure |
| [LLM08:2025 Vector and Embedding Weaknesses](2025/llm08.md) | [LLM09:2026 Vector and Embedding Weaknesses](2026/llm09.md) | carried over | same title |
| [LLM09:2025 Misinformation](2025/llm09.md) | [LLM07:2026 Misinformation](2026/llm07.md) | carried over | same title |
| [LLM10:2025 Unbounded Consumption](2025/llm10.md) | [LLM06:2026 Unbounded Consumption](2026/llm06.md) | carried over | 2026 letter: rose four places |

## Rank by edition

| Rank | 2023 (v1.1) | 2025 | 2026 |
|---|---|---|---|
| 1 | [Prompt Injection](2023/llm01.md) | [Prompt Injection](2025/llm01.md) | [Prompt Injection](2026/llm01.md) |
| 2 | [Insecure Output Handling](2023/llm02.md) | [Sensitive Information Disclosure](2025/llm02.md) | [Sensitive Information Disclosure](2026/llm02.md) |
| 3 | [Training Data Poisoning](2023/llm03.md) | [Supply Chain](2025/llm03.md) | [Excessive Agency](2026/llm03.md) |
| 4 | [Model Denial of Service](2023/llm04.md) | [Data and Model Poisoning](2025/llm04.md) | [Supply Chain](2026/llm04.md) |
| 5 | [Supply Chain Vulnerabilities](2023/llm05.md) | [Improper Output Handling](2025/llm05.md) | [Data and Model Poisoning](2026/llm05.md) |
| 6 | [Sensitive Information Disclosure](2023/llm06.md) | [Excessive Agency](2025/llm06.md) | [Unbounded Consumption](2026/llm06.md) |
| 7 | [Insecure Plugin Design](2023/llm07.md) | [System Prompt Leakage](2025/llm07.md) | [Misinformation](2026/llm07.md) |
| 8 | [Excessive Agency](2023/llm08.md) | [Vector and Embedding Weaknesses](2025/llm08.md) | [Hidden Context Exposure](2026/llm08.md) |
| 9 | [Overreliance](2023/llm09.md) | [Misinformation](2025/llm09.md) | [Vector and Embedding Weaknesses](2026/llm09.md) |
| 10 | [Model Theft](2023/llm10.md) | [Unbounded Consumption](2025/llm10.md) | [Improper Output Handling](2026/llm10.md) |
