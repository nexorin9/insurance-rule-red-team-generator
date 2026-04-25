# 医保规则 YAML 格式规范

## 规则结构

rule_id: str          # 唯一标识
name: str            # 规则名称
category: str        # 类别：antibiotic_combo | test_mutex | indication | dosage_conflict | route_taboo
description: str      # 规则描述
severity: int        # 严重程度 1-5
constraints: list    # 约束条件列表
  - type: str        # 约束类型
    fields: list     # 相关字段列表
    condition: str    # 条件表达式
    threshold: int    # 阈值（如适用）
metadata:
  source: str
  effective_date: str