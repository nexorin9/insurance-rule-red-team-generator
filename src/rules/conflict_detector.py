from src.rules.loader import Rule
from collections import defaultdict
from typing import List


def detect_conflicts(rules: List[Rule]) -> List[dict]:
    field_rules = defaultdict(list)
    for rule in rules:
        for constraint in rule.constraints:
            for field in constraint.fields:
                field_rules[field].append((rule, constraint))
    conflicts = []
    for field, rule_list in field_rules.items():
        if len(rule_list) < 2:
            continue
        thresholds = []
        for rule, constraint in rule_list:
            if constraint.type == 'max_dosage' and constraint.threshold:
                thresholds.append((rule, constraint.threshold))
        if len(thresholds) > 1:
            sorted_t = sorted(thresholds, key=lambda x: x[1])
            if sorted_t[0][1] < sorted_t[-1][1]:
                conflicts.append({
                    'field': field,
                    'type': 'threshold_conflict',
                    'rules': [r[0].rule_id for r in thresholds],
                    'message': f'字段 {field} 的阈值上限存在冲突: {[t[1] for t in thresholds]}'
                })
    return conflicts