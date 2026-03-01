# Codebase Architecture Diagram

```mermaid
flowchart TD
    subgraph Entrypoint["🚀 Entrypoint"]
        main["main.py\nrun_risk_intelligence(region)"]
    end

    subgraph PrimaryGraph["📦 src/graph_logic.py — Supply Chain Risk Graph"]
        SCState["AgentState\n─────────────────\nquery: str\nmarket_risk_report: str\nlogistics_impact: str\ninventory_risk_level: str\nfinal_recommendation: str\nhistory: List[str]"]

        MA["🌍 MarketAnalyst\nmarket_analyst_node()\nAnalyzes geopolitical &\neconomic risk signals"]
        LC["🚢 LogisticsCoordinator\nlogistics_coordinator_node()\nAssesses transit delays &\nroute disruptions"]
        IS["📦 InventoryStrategist\ninventory_strategist_node()\nCalculates stockout risks\nvs safety stock levels"]
        EO["🏢 ExecutiveOrchestrator\nexecutive_orchestrator_node()\nSummarizes all signals &\ngenerates final strategy"]
        END1(["END"])

        MA -->|"market_risk_report + history"| LC
        LC -->|"logistics_impact + history"| IS
        IS -->|"inventory_risk_level + history"| EO
        EO -->|"final_recommendation + history"| END1
    end

    subgraph SwarmGraph["🤖 src/graph.py — Strategic Swarm (Alternative)"]
        SwarmState["AgentState — src/state.py\n─────────────────────\nmessages, focus\nfindings, insights\nreport, next_step"]

        MON["👁️ monitor\nmonitor_agent()\nSearches market trends\nvia search_market_trends()"]
        ANA["🔬 analyst\nanalyst_agent()\nAnalyzes findings"]
        STR["🎯 strategist\nstrategist_agent()\nBuilds strategic report"]
        END2(["END"])

        MON -->|"next_step == analyst"| ANA
        MON -->|"next_step == end"| END2
        ANA -->|"next_step == strategist"| STR
        ANA -->|"next_step == end"| END2
        STR -->|"next_step == monitor"| MON
        STR -->|"next_step == end"| END2
    end

    subgraph Tools["🛠️ src/tools.py"]
        T1["search_market_trends(query)"]
        T2["analyze_competitor_data(competitor)"]
        T3["generate_report_section(name, content)"]
    end

    main -->|"create_supply_chain_graph()"| PrimaryGraph
    MON -.->|"calls"| T1
    ANA -.->|"calls"| T2

    style PrimaryGraph fill:#e8f4f8,stroke:#2980b9
    style SwarmGraph fill:#fef9e7,stroke:#f39c12
    style Tools fill:#eafaf1,stroke:#27ae60
    style Entrypoint fill:#f5eef8,stroke:#8e44ad
```

## Key Architectural Takeaways

| Aspect | Detail |
|---|---|
| **Primary flow** | `main.py` → `graph_logic.py` → 4-node **linear pipeline** (no branching) |
| **Agent sequence** | `MarketAnalyst` → `LogisticsCoordinator` → `InventoryStrategist` → `ExecutiveOrchestrator` → `END` |
| **Secondary flow** | `graph.py` + `agents.py` — a **conditional swarm** with potential loops (strategist can cycle back to monitor) |
| **Shared bus** | Both graphs use a typed `AgentState` dict to pass data between nodes |
| **Tools** | `tools.py` provides mock data sources, only used by the swarm agents |
```
