import json
from src.generator.testcase_generator import TestCase
from typing import List


def export_to_json(cases: List[TestCase], output_path: str):
    output = {
        'metadata': {'total_cases': len(cases), 'generated_by': 'insurance-rule-red-team-generator'},
        'test_cases': [
            {
                'rule_id': c.rule_id,
                'rule_name': c.rule_name,
                'description': c.description,
                'input_values': c.input_values,
                'expected_violation': c.expected_violation,
                'severity': c.severity,
                'fix_suggestion': c.fix_suggestion
            }
            for c in cases
        ]
    }
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)