---
title: The OWASP GenAI landscape
description: How the OWASP GenAI Security Project reports relate to each other.
---

# :material-earth: The OWASP GenAI landscape

All reports covered by this guide, grouped by area. Click a box to open it.

```mermaid
flowchart TB
  subgraph G_llm["LLM Top 10"]
    direction TB
    R_llm_top10_2026("LLM Top 10 (2026)")
    R_llm_top10_2025("LLM Top 10 (2025)")
    R_llm_top10_2023("LLM Top 10 (2023/24)")
    R_llm_top10_2026 ~~~ R_llm_top10_2025 ~~~ R_llm_top10_2023
  end
  style G_llm fill:#6f42c112,stroke:#6f42c1,stroke-width:2px
  click R_llm_top10_2026 "../llm/2026/"
  style R_llm_top10_2026 fill:#ffffff,stroke:#6f42c1
  click R_llm_top10_2025 "../llm/2025/"
  style R_llm_top10_2025 fill:#ffffff,stroke:#6f42c1
  click R_llm_top10_2023 "../llm/2023/"
  style R_llm_top10_2023 fill:#ffffff,stroke:#6f42c1
  subgraph G_agentic["Agentic AI"]
    direction TB
    R_agentic_top10_2026("Agentic Top 10 (2026)")
    R_agentic_threats_mitigations("Agentic Threats and Mitigations")
    R_securing_agentic_apps_v2("Securing Agentic Apps v2")
    R_multi_agent_threat_modeling("Multi-Agent Threat Modeling")
    R_state_of_agentic_security("State of Agentic Security")
    R_agent_name_service("Agent Name Service (ANS)")
    R_aiuc1_agentic_crosswalk("AIUC-1 Agentic Crosswalk")
    R_agentic_skills_top10_2026("Agentic Skills Top 10")
    R_agentic_top10_2026 ~~~ R_agentic_threats_mitigations ~~~ R_securing_agentic_apps_v2 ~~~ R_multi_agent_threat_modeling ~~~ R_state_of_agentic_security ~~~ R_agent_name_service ~~~ R_aiuc1_agentic_crosswalk ~~~ R_agentic_skills_top10_2026
  end
  style G_agentic fill:#d6336c12,stroke:#d6336c,stroke-width:2px
  click R_agentic_top10_2026 "../agentic/top10/"
  style R_agentic_top10_2026 fill:#ffffff,stroke:#d6336c
  click R_agentic_threats_mitigations "../agentic/agentic-threats-mitigations/"
  style R_agentic_threats_mitigations fill:#ffffff,stroke:#d6336c
  click R_securing_agentic_apps_v2 "../agentic/securing-agentic-apps-v2/"
  style R_securing_agentic_apps_v2 fill:#ffffff,stroke:#d6336c
  click R_multi_agent_threat_modeling "../agentic/multi-agent-threat-modeling/"
  style R_multi_agent_threat_modeling fill:#ffffff,stroke:#d6336c
  click R_state_of_agentic_security "../agentic/state-of-agentic-security/"
  style R_state_of_agentic_security fill:#ffffff,stroke:#d6336c
  click R_agent_name_service "../agentic/agent-name-service/"
  style R_agent_name_service fill:#ffffff,stroke:#d6336c
  click R_aiuc1_agentic_crosswalk "../agentic/aiuc1-agentic-crosswalk/"
  style R_aiuc1_agentic_crosswalk fill:#ffffff,stroke:#d6336c
  click R_agentic_skills_top10_2026 "../agentic/skills/"
  style R_agentic_skills_top10_2026 fill:#ffffff,stroke:#d6336c
  subgraph G_mcp["MCP Security"]
    direction TB
    R_mcp_top10_2025("MCP Top 10 (2025)")
    R_mcp_secure_server_dev("Secure MCP Server Development")
    R_mcp_third_party_cheatsheet("Using Third-Party MCP Servers")
    R_mcp_top10_2025 ~~~ R_mcp_secure_server_dev ~~~ R_mcp_third_party_cheatsheet
  end
  style G_mcp fill:#0ca67812,stroke:#0ca678,stroke-width:2px
  click R_mcp_top10_2025 "../mcp/top10/"
  style R_mcp_top10_2025 fill:#ffffff,stroke:#0ca678
  click R_mcp_secure_server_dev "../mcp/mcp-secure-server-dev/"
  style R_mcp_secure_server_dev fill:#ffffff,stroke:#0ca678
  click R_mcp_third_party_cheatsheet "../mcp/mcp-third-party-cheatsheet/"
  style R_mcp_third_party_cheatsheet fill:#ffffff,stroke:#0ca678
```

```mermaid
flowchart TB
  subgraph G_data["AI Data Security"]
    direction TB
    R_data_security_risks_2026("Data Security Risks (DSGAI…")
    R_data_security_bp_v2_part1("Data Security BP v2 - Part 1")
    R_data_security_bp_v2_part2("Data Security BP v2 - Part 2")
    R_data_security_bp_v2_part3("Data Security BP v2 - Part 3")
    R_data_security_bp_v1("Data Security BP v1")
    R_data_security_risks_2026 ~~~ R_data_security_bp_v2_part1 ~~~ R_data_security_bp_v2_part2 ~~~ R_data_security_bp_v2_part3 ~~~ R_data_security_bp_v1
  end
  style G_data fill:#1c7ed612,stroke:#1c7ed6,stroke-width:2px
  click R_data_security_risks_2026 "../data-security/dsgai/"
  style R_data_security_risks_2026 fill:#ffffff,stroke:#1c7ed6
  click R_data_security_bp_v2_part1 "../data-security/data-security-bp-v2-part1/"
  style R_data_security_bp_v2_part1 fill:#ffffff,stroke:#1c7ed6
  click R_data_security_bp_v2_part2 "../data-security/data-security-bp-v2-part2/"
  style R_data_security_bp_v2_part2 fill:#ffffff,stroke:#1c7ed6
  click R_data_security_bp_v2_part3 "../data-security/data-security-bp-v2-part3/"
  style R_data_security_bp_v2_part3 fill:#ffffff,stroke:#1c7ed6
  click R_data_security_bp_v1 "../data-security/data-security-bp-v1/"
  style R_data_security_bp_v1 fill:#ffffff,stroke:#1c7ed6
  subgraph G_governance["Governance and Response"]
    direction TB
    R_governance_checklist("Cybersecurity and Governance…")
    R_incident_response_guide("GenAI Incident Response")
    R_governance_checklist ~~~ R_incident_response_guide
  end
  style G_governance fill:#f08c0012,stroke:#f08c00,stroke-width:2px
  click R_governance_checklist "../governance/governance-checklist/"
  style R_governance_checklist fill:#ffffff,stroke:#f08c00
  click R_incident_response_guide "../governance/incident-response-guide/"
  style R_incident_response_guide fill:#ffffff,stroke:#f08c00
  subgraph G_redteam["Red Teaming and Testing"]
    direction TB
    R_red_teaming_guide("GenAI Red Teaming Guide")
    R_red_teaming_manual("GenAI Red Teaming Manual")
    R_red_team_vendor_eval("Red Team Vendor Evaluation")
    R_exploit_generation_v2("LLM Exploit Generation")
    R_red_teaming_guide ~~~ R_red_teaming_manual ~~~ R_red_team_vendor_eval ~~~ R_exploit_generation_v2
  end
  style G_redteam fill:#e0313112,stroke:#e03131,stroke-width:2px
  click R_red_teaming_guide "../red-teaming/red-teaming-guide/"
  style R_red_teaming_guide fill:#ffffff,stroke:#e03131
  click R_red_teaming_manual "../red-teaming/red-teaming-manual/"
  style R_red_teaming_manual fill:#ffffff,stroke:#e03131
  click R_red_team_vendor_eval "../red-teaming/red-team-vendor-eval/"
  style R_red_team_vendor_eval fill:#ffffff,stroke:#e03131
  click R_exploit_generation_v2 "../red-teaming/exploit-generation-v2/"
  style R_exploit_generation_v2 fill:#ffffff,stroke:#e03131
```

## How the lists build on each other

```mermaid
flowchart LR
  LLM["LLM Top 10<br/>model as a component"] --> AG["Agentic Top 10<br/>model as an actor"]
  TM["Agentic Threats and Mitigations<br/>T1 to T17"] --> AG
  AG --> SA["Securing Agentic Apps"]
  AG --> MCP["MCP Top 10<br/>and MCP guides"]
  LLM --> DS["Data Security Risks<br/>DSGAI01 to 21"]
  AG --> DS
  DS --> BP["Data Security<br/>Best Practices v2"]
  LLM & AG --> RT["Red Teaming<br/>guide and manual"]
  LLM & AG --> IR["Incident Response"]
  GOV["Governance checklist"] --> LLM
```

!!! tip "Rule of thumb from the 2026 LLM report"
    The LLM Top 10 owns the risk while the model is a *component* in your application. Once the model becomes an *actor* — with tools, memory and downstream consequences — pair it with the Agentic Top 10.

See the [crosswalk matrices](crosswalk.md) for entry-level mappings.
