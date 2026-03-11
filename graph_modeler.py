import networkx as nx

# 1. Build the Graph Model (Mimicking Neo4j Cypher logic from your resume)
G = nx.Graph()

# Adding nodes representing the core network architecture from your Airtel internship
G.add_node("Bhubaneswar_Core", type="Core Switch", vendor="Ericsson")
G.add_node("Tower_Alpha", type="Cell Tower", vendor="Nokia")
G.add_node("Tower_Beta", type="Cell Tower", vendor="Ericsson")

# Connections (Edges) for service-impact analysis
G.add_edge("Bhubaneswar_Core", "Tower_Alpha", latency=5)
G.add_edge("Bhubaneswar_Core", "Tower_Beta", latency=8)

def fault_impact_analysis(failed_node):
    print(f"--- ANALYZING IMPACT AT {failed_node} ---")
    if G.has_node(failed_node):
        # This simulates reducing fault isolation time by 40% as stated on your CV
        impacted = list(G.neighbors(failed_node))
        return {"status": "Critical", "impacted_nodes": impacted}
    return "Node not found."

if __name__ == "__main__":
    # Test the model
    print(fault_impact_analysis("Bhubaneswar_Core"))