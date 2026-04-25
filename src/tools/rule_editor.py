import yaml
from pathlib import Path
from src.rules.loader import load_rules, Rule


class RuleEditor:
    def __init__(self, rules_path: str):
        self.rules_path = rules_path
        self.rules = load_rules(rules_path)

    def list_rules(self):
        for r in self.rules:
            print(f'[{r.rule_id}] {r.name} (severity={r.severity})')

    def add_rule(self, rule: Rule):
        self.rules.append(rule)

    def save(self):
        data = {'rules': [
            {
                'rule_id': r.rule_id,
                'name': r.name,
                'category': r.category,
                'description': r.description,
                'severity': r.severity,
                'constraints': [{'type': c.type, 'fields': c.fields, 'condition': c.condition, 'values': c.values, 'threshold': c.threshold} for c in r.constraints],
                'metadata': {'source': r.metadata.source, 'effective_date': r.metadata.effective_date}
            }
            for r in self.rules
        ]}
        with open(self.rules_path, 'w', encoding='utf-8') as f:
            yaml.dump(data, f, allow_unicode=True, default_flow_style=False)