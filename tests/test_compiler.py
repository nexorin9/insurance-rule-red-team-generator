import pytest
from src.rules.loader import load_rules
from src.solver.compiler import compile_rules_to_cp_model


def test_compile():
    rules = load_rules('src/rules/medical_insurance_rules.yaml')
    model, variables = compile_rules_to_cp_model(rules)
    assert model is not None
    assert len(variables) > 0