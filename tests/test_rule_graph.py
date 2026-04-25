import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from src.rules.loader import load_rules
from src.graph.rule_graph import build_rule_graph


def test_build_rule_graph():
    rules = load_rules('src/rules/medical_insurance_rules.yaml')
    graph = build_rule_graph(rules)
    assert graph.G.number_of_nodes() > 0
    assert graph.G.number_of_edges() > 0