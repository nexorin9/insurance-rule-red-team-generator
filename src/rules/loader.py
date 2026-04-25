import yaml
from dataclasses import dataclass
from typing import Any, List


@dataclass
class Constraint:
    type: str
    fields: List[str]
    condition: str
    values: Any = None
    threshold: Any = None


@dataclass
class RuleMetadata:
    source: str
    effective_date: str


@dataclass
class Rule:
    rule_id: str
    name: str
    category: str
    description: str
    severity: int
    constraints: List[Constraint]
    metadata: RuleMetadata


def load_rules(yaml_path: str) -> List[Rule]:
    with open(yaml_path, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f)
    rules = []
    for r in data.get('rules', []):
        meta = r.get('metadata', {})
        constraints = [Constraint(**c) for c in r.get('constraints', [])]
        rules.append(Rule(
            rule_id=r['rule_id'],
            name=r['name'],
            category=r['category'],
            description=r['description'],
            severity=r['severity'],
            constraints=constraints,
            metadata=RuleMetadata(
                source=meta.get('source', ''),
                effective_date=meta.get('effective_date', '')
            )
        ))
    return rules