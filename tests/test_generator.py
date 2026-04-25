import pytest
from src.rules.loader import load_rules
from src.generator.testcase_generator import generate_test_cases



def test_generate():
    rules = load_rules('src/rules/medical_insurance_rules.yaml')
    cases = generate_test_cases(rules)
    assert len(cases) > 0
    assert all(c.rule_id.startswith('R_') for c in cases)