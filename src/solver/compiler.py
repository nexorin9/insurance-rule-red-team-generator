from ortools.sat.python.cp_model import CpModel
from typing import List


def compile_rules_to_cp_model(rules: List) -> tuple:
    model = CpModel()
    variables = {}
    for rule in rules:
        for constraint in rule.constraints:
            for field in constraint.fields:
                if field not in variables:
                    if constraint.type in ('max_threshold',):
                        variables[field] = model.NewIntVar(0, 100000, field)
                    elif constraint.type in ('forbidden_combination',):
                        variables[field] = model.NewIntVar(0, 1000, field)
                    elif constraint.type == 'requires_authorization':
                        variables[field] = model.NewBoolVar(field)
                    elif constraint.type == 'forbidden_route':
                        variables[field] = model.NewIntVar(0, 10, field)
    for rule in rules:
        for constraint in rule.constraints:
            if constraint.type == 'max_threshold':
                threshold = constraint.threshold
                for field in constraint.fields:
                    if field in variables:
                        model.Add(variables[field] <= threshold)
    return model, variables