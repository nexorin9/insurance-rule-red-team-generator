from dataclasses import dataclass
from typing import List
from src.rules.loader import Rule


@dataclass
class TestCase:
    rule_id: str
    rule_name: str
    description: str
    input_values: dict
    expected_violation: bool
    severity: int
    fix_suggestion: str


def generate_test_cases(rules: List[Rule], max_per_rule: int = 10) -> List[TestCase]:
    output = []
    for rule in rules:
        for constraint in rule.constraints:
            suggestion = _generate_fix_suggestion(constraint)
            input_vals = {f: _default_value(constraint.type) for f in constraint.fields}
            output.append(TestCase(
                rule_id=rule.rule_id,
                rule_name=rule.name,
                description=f'测试用例：{rule.name} (规则ID: {rule.rule_id})',
                input_values=input_vals,
                expected_violation=False,
                severity=rule.severity,
                fix_suggestion=suggestion
            ))
    return output


def _generate_fix_suggestion(constraint) -> str:
    suggestions = {
        'forbidden_combination': '建议增加联用限制校验规则',
        'max_dosage': f'建议设置剂量上限为 {constraint.threshold}',
        'requires_authorization': '建议增加超适应症审批流程',
        'forbidden_route': '建议增加给药途径校验',
    }
    return suggestions.get(constraint.type, '建议检查规则定义')



def _default_value(constraint_type: str) -> int:
    return 0