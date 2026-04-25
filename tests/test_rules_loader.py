import pytest
import sys
sys.path.insert(0, 'src')
from rules.loader import load_rules


def test_load_rules():
    rules = load_rules('src/rules/medical_insurance_rules.yaml')
    assert len(rules) >= 5
    assert all(r.rule_id.startswith('R_') for r in rules)
    assert all(r.severity in range(1, 6) for r in rules)