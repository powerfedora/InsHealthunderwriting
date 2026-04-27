# InsHealthunderwriting

一个用于**健康险投保问卷/健康告知材料**的结构化核保审查助手（风险点提取、核保关注点、补问与补件建议）。

> 本技能用于问卷内容整理与风险识别，**不输出最终承保/拒保/加费/除外/延期等正式核保结论**。

## 文件结构

```
.
├── SKILL.md
├── assets/
│   ├── health-intake-example.json
│   └── health-questionnaire-template.md
├── references/
│   ├── followup-guidance.md
│   ├── health-risk-dimensions.md
│   ├── output-schema.md
│   └── system-based-signals.md
└── scripts/
    └── generate_health_questionnaire_report.py
```

## 快速开始

生成示例报告：

```bash
python scripts/generate_health_questionnaire_report.py --input assets/health-intake-example.json --format json
```

对你自己的材料（纯文本）：

```bash
python scripts/generate_health_questionnaire_report.py --input your_input.txt
```

## License

MIT

