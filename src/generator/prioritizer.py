from src.generator.testcase_generator import TestCase
from typing import List


def prioritize_cases(cases: List[TestCase], history_violation_freq: dict = None) -> List[TestCase]:
    if history_violation_freq is None:
        history_violation_freq = {}
    scored = []
    for case in cases:
        base_score = case.severity * 10
        hist_freq = history_violation_freq.get(case.rule_id, 0)
        priority = base_score + min(hist_freq, 10)
        scored.append((priority, case))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [c for _, c in scored]