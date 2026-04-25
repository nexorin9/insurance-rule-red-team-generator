from src.generator.testcase_generator import TestCase
from typing import List
import json

SEVERITY_COLORS_HTML = {
    5: '#dc3545',
    4: '#fd7e14',
    3: '#ffc107',
    2: '#28a745',
    1: '#6c757d'
}


def generate_html(cases: List[TestCase]) -> str:
    cases_data = json.dumps([
        {
            'rule_id': c.rule_id,
            'rule_name': c.rule_name,
            'description': c.description,
            'input_values': c.input_values,
            'severity': c.severity,
            'fix_suggestion': c.fix_suggestion
        }
        for c in cases
    ], ensure_ascii=False)
    colors_json = json.dumps(SEVERITY_COLORS_HTML)
    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>医保规则反向测试用例报告</title>
<style>
body {{ font-family: monospace; margin: 20px; background: #f5f5f5; }}
.container {{ max-width: 1200px; margin: 0 auto; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }}
h1 {{ color: #333; text-align: center; }}
.filters {{ margin-bottom: 20px; padding: 15px; background: #f8f9fa; border-radius: 4px; }}
.case {{ border-left: 4px solid #ccc; margin: 10px 0; padding: 15px; background: #fafafa; }}
.severity-badge {{ padding: 2px 8px; border-radius: 4px; color: white; font-size: 12px; }}
.search-input {{ padding: 8px; width: 300px; border: 1px solid #ddd; border-radius: 4px; }}
</style>
</head>
<body>
<div class="container">
<h1>医保稽核规则反向测试用例报告</h1>
<div class="filters">
<input type="text" id="search" class="search-input" placeholder="搜索规则ID或名称...">
<span id="count"></span>
</div>
<div id="cases"></div>
</div>
<script>
const casesData = {cases_data};
const SEVERITY_COLORS = {colors_json};
function renderCases(filter) {{
    const filtered = filter ? casesData.filter(c => c.rule_id.includes(filter) || c.rule_name.includes(filter)) : casesData;
    document.getElementById('count').textContent = `共 ${{filtered.length}} 条`;
    document.getElementById('cases').innerHTML = filtered.map(c => `
        <div class="case" style="border-left-color: ${{SEVERITY_COLORS[c.severity]}}">
            <strong>${{c.rule_id}}</strong>
            <span class="severity-badge" style="background:${{SEVERITY_COLORS[c.severity]}}">严重程度 ${{c.severity}}</span>
            <div>${{c.rule_name}}</div>
            <div>输入值: ${{JSON.stringify(c.input_values)}}</div>
            <div>修复建议: ${{c.fix_suggestion}}</div>
        </div>
    `).join('');
}}
document.getElementById('search').addEventListener('input', e => renderCases(e.target.value));
renderCases();
</script>
</body>
</html>'''
    return html