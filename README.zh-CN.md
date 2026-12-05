<div align="center">

# No, Stop! GPT!

[![Agent Skill](https://img.shields.io/badge/Agent-Skill-22c55e?style=flat-square)](./skills/no-stop-gpt/SKILL.md)
[![License: SATA 2.1 (modified)](https://img.shields.io/badge/License-SATA%202.1%20%28modified%29-0f172a?style=flat-square)](./LICENSE.txt)

[English](./README.md)

<img src="./assets/mascot.png" alt="No, Stop! GPT! 看板娘——过度设计被抓现行的 GPT 娘" width="240">

</div>

面向编程智能体的 Agent Skill，防止模型堆砌无用抽象、重复状态、静默兜底和冗长界面文案，以恰当的复杂度完成全部需求。

## 核心特性

- **Prevent**：先复用现有代码与依赖，在满足需求的前提下优先选择概念更少的方案。
- **Audit**：只读复杂度审查，输出带证据的保留 / 移除 / 简化 / 待定结论。
- **Sweep**：按范围精简并激进清理旧代码——删除死路径、修复调用方、追删新暴露的无用代码并验证行为。
- **Less is more**：删减冗余副标题、提示卡片和解释性文案，保留清晰操作与必要报错。

## 安装

使用 [skills CLI](https://github.com/vercel-labs/skills)：

```bash
npx skills add klarkxy/no-stop-gpt
```

也可以手动将整个 `skills/no-stop-gpt/` 目录（包含 `SKILL.md`、`references/`、`agents/` 与 `LICENSE.txt`）复制到智能体的技能目录。手动升级时请整目录替换以清除已退役的参考文件。

## 使用

显式调用 `no-stop-gpt`，或由支持自动发现的宿主按需触发：

| 模式 | 请求示例 | 行为 |
| --- | --- | --- |
| **Prevent** | “用 no-stop-gpt 实现这个功能。” | 实现时遵循简洁与复用原则。 |
| **Audit** | “审查这个 diff 的过度设计。” | 只读输出带证据的审查结论，不修改文件。 |
| **Sweep** | “精简这个子系统，移除不需要的代码。” | 删除旧路径、修复依赖并验证结果。 |
| **Less is more** | “用 no-stop-gpt 的 Less is more，精简这个页面的文字。” | 删除冗余界面文案，保持操作清晰。 |

只读审查请求不会改动文件；明确的实现或清理请求授权在指定范围内直接修改。完整规则与按需加载指南见 [SKILL.md](./skills/no-stop-gpt/SKILL.md)。

## 目录结构

```text
skills/no-stop-gpt/
├── SKILL.md                # 技能入口与按需路由规则
├── agents/openai.yaml      # 智能体界面元数据
├── LICENSE.txt             # 随技能目录打包的许可证副本
└── references/             # 按需加载指南（设计启发、反模式、Sweep、旧代码清理、前端文案、来源）
scripts/
└── lint_skill.py           # 技能结构、编码、许可证一致性与本地链接校验脚本
```

## 校验

```bash
python3 scripts/lint_skill.py
```

## 致谢与参考

规则改写自社区实践与经典软件设计文献，完整来源与致谢见 [references/sources.md](./skills/no-stop-gpt/references/sources.md)。

## 许可证

[SATA 2.1（本项目修改版）](./LICENSE.txt)，基于[原版 SATA 许可证](https://github.com/zTrix/sata-license)。
