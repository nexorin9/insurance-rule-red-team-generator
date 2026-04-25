from ortools.sat.python.cp_model import CpModel, CpSolver
from typing import List, Generator
from dataclasses import dataclass


@dataclass
class ViolationPath:
    rule_id: str
    input_values: dict
    severity: int


def enumerate_near_violation_paths(rules: List, max_per_rule: int = 10) -> Generator[List[ViolationPath], None, None]:
    for rule in rules:
        paths = []
        for constraint in rule.constraints:
            if constraint.type not in ('max_dosage', 'forbidden_combination'):
                continue
            model = CpModel()
            vars_dict = {}
            for field in constraint.fields:
                if constraint.type == 'max_dosage':
                    vars_dict[field] = model.NewIntVar(0, 1000, field)
                elif constraint.type == 'forbidden_combination':
                    vars_dict[field] = model.NewIntVar(0, 100, field)
            if constraint.type == 'max_dosage' and constraint.threshold:
                for field in constraint.fields:
                    if field in vars_dict:
                        model.Add(vars_dict[field] <= constraint.threshold)
            solver = CpSolver()
            status = solver.Solve(model)
            if int(status) >= 2:
                vals = {f: solver.Value(v) for f, v in vars_dict.items()}
                paths.append(ViolationPath(
                    rule_id=rule.rule_id,
                    input_values=vals,
                    severity=rule.severity
                ))
        yield paths[:max_per_rule]