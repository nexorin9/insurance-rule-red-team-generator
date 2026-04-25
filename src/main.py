#!/usr/bin/env python3
import argparse
from src.rules.loader import load_rules
from src.rules.conflict_detector import detect_conflicts
from src.generator.testcase_generator import generate_test_cases
from src.generator.prioritizer import prioritize_cases
from src.reporter.cli_reporter import print_report
from src.reporter.html_reporter import generate_html
from src.exporter.json_exporter import export_to_json
from src.exporter.csv_exporter import export_to_csv


def main():
    parser = argparse.ArgumentParser(description='医保稽核规则反向测试用例生成器')
    parser.add_argument('--rules', '-r', default='src/rules/medical_insurance_rules.yaml', help='规则文件路径')
    parser.add_argument('--output', '-o', default=None, help='输出文件路径')
    parser.add_argument('--format', '-f', choices=['cli', 'html'], default='cli', help='输出格式')
    parser.add_argument('--output-format', choices=['json', 'csv'], default=None, help='导出格式')
    parser.add_argument('--prioritize', action='store_true', help='按优先级排序')
    args = parser.parse_args()
    rules = load_rules(args.rules)
    conflicts = detect_conflicts(rules)
    if conflicts:
        print(f'\n[!] 检测到 {len(conflicts)} 个规则冲突:')
        for c in conflicts:
            print(f'  - {c["message"]}')
    cases = generate_test_cases(rules)
    if args.prioritize:
        cases = prioritize_cases(cases)
    if args.format == 'cli':
        print_report(cases)
    elif args.format == 'html':
        print(generate_html(cases))
    if args.output:
        if args.output_format == 'json':
            export_to_json(cases, args.output)
            print(f'JSON 已保存至: {args.output}')
        elif args.output_format == 'csv':
            export_to_csv(cases, args.output)
            print(f'CSV 已保存至: {args.output}')


if __name__ == '__main__':
    main()