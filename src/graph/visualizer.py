from src.graph.rule_graph import RuleGraph


def generate_mermaid_diagram(graph: RuleGraph) -> str:
    lines = ['graph TD']
    for node, data in graph.G.nodes(data=True):
        if data.get('type') == 'rule':
            node_name = data["data"].name
            lines.append(f'  {node}["{node_name}"]')
        else:
            lines.append(f'  {node}("{data["data"]}")')
    for u, v, d in graph.G.edges(data=True):
        if d.get('type') == 'rule_dependence':
            lines.append(f'  {u} --> {v}')
        elif d.get('type') == 'rule_field':
            lines.append(f'  {u} -.-> {v}')
    return '\n'.join(lines)