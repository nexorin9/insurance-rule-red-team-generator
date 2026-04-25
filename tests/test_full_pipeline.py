import pytest
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.rules.loader import load_rules
from src.rules.conflict_detector import detect_conflicts
from src.generator.testcase_generator import generate_test_cases
from src.generator.prioritizer import prioritize_cases
from src.exporter.json_exporter import export_to_json
import json
import tempfile


def test_full_pipeline():
    rules = load_rules('src/rules/medical_insurance_rules.yaml')
    assert len(rules) > 0
    conflicts = detect_conflicts(rules)
    assert isinstance(conflicts, list)
    cases = generate_test_cases(rules)
    assert len(cases) > 0
    prioritized = prioritize_cases(cases)
    assert len(prioritized) == len(cases)
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False, encoding='utf-8') as f:
        tmp_path = f.name
    try:
        export_to_json(prioritized, tmp_path)
        with open(tmp_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        assert data['metadata']['total_cases'] == len(prioritized)
    finally:
        os.unlink(tmp_path)


def test_rules_not_empty():
    rules = load_rules('src/rules/medical_insurance_rules.yaml')
    for r in rules:
        assert r.rule_id
        assert r.name
        assert r.severity in range(1, 6)