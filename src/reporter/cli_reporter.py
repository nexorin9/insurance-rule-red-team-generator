from src.generator.testcase_generator import TestCase
from typing import List

SEVERITY_COLORS = {
    5: '\033[91m',
    4: '\033[93m',
    3: '\033[94m',
    2: '\033[92m',
    1: '\033[90m'
}
RESET = '\033[0m'


def print_report(cases: List[TestCase]):
    print('\n' + '='*80)
    print('  医保稽核规则反向测试用例报告'.center(80))
    print('='*80)
    for case in cases:
        color = SEVERITY_COLORS.get(case.severity, '')
        print(f'{color}[{case.rule_id}]{RESET} [{case.severity}] {case.rule_name}')
        print(f'  输入值: {case.input_values}')
        print(f'  修复建议: {case.fix_suggestion}')
        print('-'*80)
    print(f'\n共生成 {len(cases)} 条测试用例\n')