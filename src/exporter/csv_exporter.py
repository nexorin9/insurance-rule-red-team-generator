import csv
from src.generator.testcase_generator import TestCase
from typing import List


def export_to_csv(cases: List[TestCase], output_path: str):
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['rule_id', 'rule_name', 'description', 'input_values', 'expected_violation', 'severity', 'fix_suggestion'])
        writer.writeheader()
        for c in cases:
            writer.writerow({'rule_id': c.rule_id, 'rule_name': c.rule_name, 'description': c.description, 'input_values': str(c.input_values), 'expected_violation': c.expected_violation, 'severity': c.severity, 'fix_suggestion': c.fix_suggestion})