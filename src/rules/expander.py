import yaml
import re
from pathlib import Path


def expand_includes(yaml_content: str, base_dir: Path) -> str:
    include_pattern = re.compile(r'!include\s+(\S+)')
    def replace_include(match):
        include_file = match.group(1)
        include_path = base_dir / include_file
        if include_path.exists():
            with open(include_path, 'r', encoding='utf-8') as f:
                return f.read()
        return ''
    return include_pattern.sub(replace_include, yaml_content)


def parse_with_expander(yaml_path: str) -> dict:
    base_dir = Path(yaml_path).parent
    with open(yaml_path, 'r', encoding='utf-8') as f:
        content = f.read()
    expanded = expand_includes(content, base_dir)
    return yaml.safe_load(expanded)