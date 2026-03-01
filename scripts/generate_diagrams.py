import base64
import json
import os
import requests

def generate_diagram(name, code):
    encoded = base64.b64encode(code.encode()).decode()
    # Use a high contrast technical theme for the title
    url = f"https://mermaid.ink/img/{encoded}?theme=dark&bgColor=1a1a1a"
    print(f"Generating diagram: {name}")
    response = requests.get(url)
    if response.status_code == 200:
        os.makedirs('images', exist_ok=True)
        with open(f"images/{name}_diagram.png", 'wb') as f:
            f.write(response.content)
        print(f"Successfully saved images/{name}_diagram.png")
    else:
        print(f"Failed to generate diagram {name}: {response.status_code}")

diagrams = {
    "title": """
graph TD
    subgraph "Supply Chain Intelligence Hub"
        Decision[("Executive Decision Engine")]
    end
    
    Market[("Global Market Signals")] --> Engine
    Logistics[("Real-time Transit Data")] --> Engine
    Inventory[("Multimodal Store Metrics")] --> Engine
    
    Engine{{"Autonomous Risk Agent"}}
    
    Engine --> Strategic["Strategic Sourcing"]
    Engine --> Tactical["Inventory Leveling"]
    Engine --> Operational["Route Optimization"]
    
    classDef default fill:#1a1a1a,stroke:#4f46e5,stroke-width:2px,color:#fff;
    classDef highlight fill:#4f46e5,stroke:#fff,stroke-width:2px,color:#fff;
    class Engine highlight;
""",
    "architecture": """
graph LR
    User([Supply Chain Mgr]) --> UI[Streamlit Dashboard]
    UI --> Orchestrator["LangGraph Orchestrator"]
    
    subgraph Agents
        MarketAgent["Global Market Agent"]
        LogisticsAgent["Logistics Risk Agent"]
        InventoryAgent["Inventory Balance Agent"]
    end
    
    Orchestrator --> MarketAgent
    Orchestrator --> LogisticsAgent
    Orchestrator --> InventoryAgent
    
    MarketAgent --> Search["Tavily Search API"]
    LogisticsAgent --> Maps["Google Maps/Weather APIs"]
    InventoryAgent --> ERP["SAP/ERP Connector"]
    
    Agents --> Collector["Risk Intelligence Collector"]
    Collector --> Orchestrator
    Orchestrator --> Summary["Strategic Risk Report"]
""",
    "flow": """
sequenceDiagram
    participant Manager as Supply Chain Mgr
    participant Graph as LangGraph Orchestrator
    participant Market as Market Agent
    participant Logistics as Logistics Agent
    participant Inventory as Inventory Agent
    
    Manager->>Graph: Trigger Risk Analysis
    Graph->>Market: Assess Geopolitical Risks
    Market-->>Graph: Middle East Transit Issues Found
    Graph->>Logistics: Estimate Lead Time Impact
    Logistics-->>Graph: +12 Days for Suez Rerouting
    Graph->>Inventory: Check Stock Safety Levels
    Inventory-->>Graph: Alert: Stockout in 5 Days
    Graph->>Manager: Recommended: Pull Forward Singapore Order
"""
}

def generate_excalidraw_diagram():
    """
    Generate an Excalidraw (.excalidraw) diagram of the Supply Chain Risk
    Intelligence agent graph from src/graph_logic.py and save it to
    images/supply_chain_agent_graph.excalidraw.

    Graph structure mirrored from graph_logic.py:
      START → MarketAnalyst → LogisticsCoordinator
            → InventoryStrategist → ExecutiveOrchestrator → END
    """

    # ── Layout constants ────────────────────────────────────────────────────
    NODE_W, NODE_H = 260, 80
    EL_W, EL_H = 160, 50
    GAP = 40
    CENTER_X = 400
    X_RECT = CENTER_X - NODE_W // 2
    X_EL = CENTER_X - EL_W // 2

    y_start     = 60
    y_market    = y_start     + EL_H   + GAP
    y_logistics = y_market    + NODE_H + GAP
    y_inventory = y_logistics + NODE_H + GAP
    y_executive = y_inventory + NODE_H + GAP
    y_end       = y_executive + NODE_H + GAP

    # ── ID helpers ──────────────────────────────────────────────────────────
    def shape_id(name):  return f"shape-{name}"
    def text_id(name):   return f"text-{name}"
    def arrow_id(s, d):  return f"arrow-{s}-{d}"

    # ── Element builders ────────────────────────────────────────────────────
    def make_shape(name, stype, x, y, w, h, bg, stroke="#1e1e2e"):
        return {
            "id": shape_id(name),
            "type": stype,
            "x": x, "y": y, "width": w, "height": h,
            "angle": 0,
            "strokeColor": stroke,
            "backgroundColor": bg,
            "fillStyle": "solid",
            "strokeWidth": 2,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "groupIds": [],
            "frameId": None,
            "roundness": {"type": 3} if stype == "rectangle" else {"type": 2},
            "seed": abs(hash(name)) % 65535,
            "version": 1, "versionNonce": 1,
            "isDeleted": False,
            "boundElements": [],          # arrow IDs added later
            "updated": 1, "link": None, "locked": False,
        }

    def make_bound_text(name, x, y, w, h, content, font_size=16, color="#1e1e2e"):
        line_count = content.count("\n") + 1
        text_h = font_size * 1.25 * line_count
        return {
            "id": text_id(name),
            "type": "text",
            "x": x,
            "y": y + (h - text_h) / 2,
            "width": w, "height": text_h,
            "angle": 0,
            "strokeColor": color,
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1, "strokeStyle": "solid",
            "roughness": 1, "opacity": 100,
            "groupIds": [], "frameId": None, "roundness": None,
            "seed": abs(hash(name + "t")) % 65535,
            "version": 1, "versionNonce": 1,
            "isDeleted": False,
            "text": content,
            "fontFamily": 1,
            "fontSize": font_size,
            "textAlign": "center",
            "verticalAlign": "middle",
            "baseline": font_size,
            "updated": 1, "link": None, "locked": False,
            "boundElements": [],
            "containerId": shape_id(name),
            "originalText": content,
            "lineHeight": 1.25,
        }

    def make_arrow(src, dst, x1, y1, x2, y2):
        dx, dy = x2 - x1, y2 - y1
        return {
            "id": arrow_id(src, dst),
            "type": "arrow",
            "x": x1, "y": y1,
            "width": abs(dx), "height": abs(dy),
            "angle": 0,
            "strokeColor": "#4f46e5",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 2, "strokeStyle": "solid",
            "roughness": 1, "opacity": 100,
            "groupIds": [], "frameId": None,
            "roundness": {"type": 2},
            "seed": abs(hash(arrow_id(src, dst))) % 65535,
            "version": 1, "versionNonce": 1,
            "isDeleted": False,
            "points": [[0, 0], [dx, dy]],
            "lastCommittedPoint": None,
            "startBinding": {"elementId": shape_id(src), "focus": 0, "gap": 5},
            "endBinding":   {"elementId": shape_id(dst), "focus": 0, "gap": 5},
            "startArrowhead": None,
            "endArrowhead": "arrow",
            "updated": 1, "link": None, "locked": False,
            "boundElements": [],
        }

    # ── Node definitions ────────────────────────────────────────────────────
    node_defs = {
        "start":     ("ellipse",    X_EL,   y_start,     EL_W,   EL_H,   "#a6e3a1"),
        "market":    ("rectangle",  X_RECT, y_market,    NODE_W, NODE_H, "#89b4fa"),
        "logistics": ("rectangle",  X_RECT, y_logistics, NODE_W, NODE_H, "#fab387"),
        "inventory": ("rectangle",  X_RECT, y_inventory, NODE_W, NODE_H, "#a6e3a1"),
        "executive": ("rectangle",  X_RECT, y_executive, NODE_W, NODE_H, "#cba6f7"),
        "end":       ("ellipse",    X_EL,   y_end,       EL_W,   EL_H,   "#f38ba8"),
    }

    node_labels = {
        "start":     ("START",                                   14),
        "market":    ("Market Analyst\nGeopolitical Risk",       16),
        "logistics": ("Logistics Coordinator\nTransit & Routes", 15),
        "inventory": ("Inventory Strategist\nStock Risk",        16),
        "executive": ("Executive Orchestrator\nFinal Report",    15),
        "end":       ("END",                                     14),
    }

    # Directed edges (matches graph_logic.py)
    connections = [
        ("start",     "market"),
        ("market",    "logistics"),
        ("logistics", "inventory"),
        ("inventory", "executive"),
        ("executive", "end"),
    ]

    # ── Build shapes and register arrow bindings ─────────────────────────
    shapes = {}
    for name, (stype, x, y, w, h, bg) in node_defs.items():
        shapes[name] = make_shape(name, stype, x, y, w, h, bg)

    for src, dst in connections:
        aid = arrow_id(src, dst)
        shapes[src]["boundElements"].append({"id": aid, "type": "arrow"})
        shapes[dst]["boundElements"].append({"id": aid, "type": "arrow"})
        # also register text as a bound element
    for name in node_defs:
        shapes[name]["boundElements"].append({"id": text_id(name), "type": "text"})

    # ── Build bound text labels ──────────────────────────────────────────
    texts = {}
    for name, (stype, x, y, w, h, _) in node_defs.items():
        content, fs = node_labels[name]
        texts[name] = make_bound_text(name, x, y, w, h, content, fs)

    # ── Build arrows (bottom-center → top-center) ────────────────────────
    def bottom_center(n):
        s = shapes[n]
        return s["x"] + s["width"] / 2, s["y"] + s["height"]

    def top_center(n):
        s = shapes[n]
        return s["x"] + s["width"] / 2, s["y"]

    arrows = [make_arrow(s, d, *bottom_center(s), *top_center(d)) for s, d in connections]

    # ── Title text ───────────────────────────────────────────────────────
    title = {
        "id": "title-main",
        "type": "text",
        "x": CENTER_X - 230,
        "y": 10,
        "width": 460, "height": 35,
        "angle": 0,
        "strokeColor": "#4f46e5",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1, "strokeStyle": "solid",
        "roughness": 1, "opacity": 100,
        "groupIds": [], "frameId": None, "roundness": None,
        "seed": 9999, "version": 1, "versionNonce": 1,
        "isDeleted": False,
        "text": "Supply Chain Risk Intelligence — Agent Graph",
        "fontFamily": 1,
        "fontSize": 22,
        "textAlign": "center",
        "verticalAlign": "top",
        "baseline": 20,
        "updated": 1, "link": None, "locked": False,
        "boundElements": [], "containerId": None,
        "originalText": "Supply Chain Risk Intelligence — Agent Graph",
        "lineHeight": 1.25,
    }

    # ── Assemble & write ─────────────────────────────────────────────────
    node_order = ["start", "market", "logistics", "inventory", "executive", "end"]
    elements = (
        [title]
        + [shapes[n] for n in node_order]
        + [texts[n]  for n in node_order]
        + arrows
    )

    diagram = {
        "type": "excalidraw",
        "version": 2,
        "source": "https://excalidraw.com",
        "elements": elements,
        "appState": {
            "gridSize": None,
            "viewBackgroundColor": "#1a1a2e",
        },
        "files": {},
    }

    os.makedirs("images", exist_ok=True)
    output_path = "images/supply_chain_agent_graph.excalidraw"
    with open(output_path, "w") as f:
        json.dump(diagram, f, indent=2)
    print(f"Successfully saved {output_path}")


if __name__ == "__main__":
    for name, code in diagrams.items():
        generate_diagram(name, code)
    generate_excalidraw_diagram()
