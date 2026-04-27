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

### 用 npx 安装到你的项目（推荐）

在你的项目根目录执行（会安装到 `./.agents/skills/InsHealthunderwriting`）：

```bash
npx github:powerfedora/InsHealthunderwriting
```

指定安装目录（例如你已在某个 monorepo 子目录里）：

```bash
npx github:powerfedora/InsHealthunderwriting --dir .agents/skills/InsHealthunderwriting
```

如果目标目录已存在并希望覆盖：

```bash
npx github:powerfedora/InsHealthunderwriting --force
```

### 直接运行脚本生成报告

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

