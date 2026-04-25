import networkx as nx
from dataclasses import dataclass
from typing import List


@dataclass
class RuleGraph:
    G: nx.DiGraph
    rule_map: dict


def build_rule_graph(rules: List) -> RuleGraph:
    G = nx.DiGraph()
    rule_map = {}
    for rule in rules:
        G.add_node(rule.rule_id, type='rule', data=rule)
        rule_map[rule.rule_id] = rule
        for constraint in rule.constraints:
            for field in constraint.fields:
                if not G.has_node(field):
                    G.add_node(field, type='field', data=field)
                G.add_edge(rule.rule_id, field, type='rule_field')
    for r1 in rules:
        for r2 in rules:
            if r1 != r2:
                c1_fields = set(f for c in r1.constraints for f in c.fields)
                c2_fields = set(f for c in r2.constraints for f in c.fields)
                if c1_fields & c2_fields:
                    G.add_edge(r1.rule_id, r2.rule_id, type='rule_dependence')
    return RuleGraph(G=G, rule_map=rule_map)