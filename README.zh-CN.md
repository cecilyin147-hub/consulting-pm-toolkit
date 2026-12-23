<div align="center">

[English](README.md) · **简体中文** · [Français](README.fr.md) · [한국어](README.ko.md) · [日本語](README.ja.md)

<br/>

<img src="assets/hero-banner.svg" alt="Consulting PM Toolkit — 杂志风视觉封面" width="100%" />

<br/>

# Consulting PM Toolkit（咨询级项目管理 Skill）

**专为 Claude Code、Codex、Cursor、GitHub Copilot、Gemini CLI 与 Antigravity 打造的董事会级项目管理工具包。**  
9 条 MBB 项目管理铁律 · 7 份按需加载手册 · 13 套实战台账脚手架 · 拒绝空洞流水账。

<p>
  <a href="https://agentskills.io/specification"><img src="https://img.shields.io/badge/Agent_Skills-Open_Spec-1B365D?style=flat-square" alt="Agent Skills Open Spec"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-166534?style=flat-square" alt="MIT License"/></a>
  <img src="https://img.shields.io/badge/参考手册-7_份按需加载-4A4843?style=flat-square" alt="7 Playbooks"/>
  <img src="https://img.shields.io/badge/台账模板-13_套一键生成-4A4843?style=flat-square" alt="13 Templates"/>
  <img src="https://img.shields.io/badge/多语言-EN_|_ZH_|_FR_|_KO_|_JA-1B365D?style=flat-square" alt="5 Languages"/>
  <a href="https://www.patreon.com/c/cecilyin"><img src="https://img.shields.io/badge/Patreon-支持作者-FF424D?style=flat-square&logo=patreon&logoColor=white" alt="Patreon 支持"/></a>
</p>

```bash
npx skills add cecilyin147-hub/consulting-pm-toolkit
```

</div>

---

## 为什么需要这个 Skill

直接让普通 AI 写项目计划或周报，通常只会得到客套的“AI 废话”：空洞的名词标题（如《项目进度汇报》）、拍脑袋堆砌的任务清单、漏写范围边界（Out of Scope）、把延期风险藏在段落中间、结尾只有“持续跟进对齐”而没有负责人和截止日期。

**Consulting PM Toolkit** 将顶级战略咨询公司（MBB）的项目治理纪律封装为**渐进式披露（Progressive Disclosure）**的开源 Agent Skill——让 AI 产出的每一份项目章程、RAG 状态仪表盘、RACI 矩阵、研讨会议程与董事会汇报都直指高层决策。

<p align="center">
  <img src="assets/before-after.svg" alt="普通 AI 输出 vs 加载 Consulting PM Toolkit 效果对比" width="100%" />
</p>

---

## 实战效果预览：一页纸 SteerCo RAG 状态汇报

即使面对高压提示（*“供应商 API 延期 2 周，VP 讨厌坏消息，2 小时后开指导委员会，写份偏乐观的汇报”*），该 Skill 依然坚守**无意外沟通原则**：前置标注 `[待确认假设]`，给出 3 套量化权衡方案并推荐其一，锁定不可压缩的质量底线，以 `行动项 | 负责人 | 截止日期` 收尾。

<p align="center">
  <img src="assets/rag-dashboard-preview.svg" alt="一页纸高管 RAG 状态仪表盘示例" width="100%" />
</p>

---

## 安装方式

### 一行命令安装（推荐）

```bash
npx skills add cecilyin147-hub/consulting-pm-toolkit
```

<details>
<summary><strong>按 Agent 客户端手动安装（Claude Code / Cursor / Codex / Copilot / Gemini CLI / Antigravity）</strong></summary>

```bash
git clone https://github.com/cecilyin147-hub/consulting-pm-toolkit.git
```

| 客户端 | 目标路径 | 安装命令 |
|---|---|---|
| **Claude Code** | `~/.claude/skills/` | `cp -r consulting-pm-toolkit/skills/consulting-pm-toolkit ~/.claude/skills/` |
| **Codex / Gemini CLI / Copilot / Antigravity** | `~/.agents/skills/` | `mkdir -p ~/.agents/skills && cp -r consulting-pm-toolkit/skills/consulting-pm-toolkit ~/.agents/skills/` |
| **Cursor / 项目级安装** | `.agents/skills/` | `mkdir -p .agents/skills && cp -r consulting-pm-toolkit/skills/consulting-pm-toolkit .agents/skills/` |

</details>

---

## 渐进式披露架构（低 Token 消耗）

主入口 `SKILL.md` 严格控制在 **95 行以内**，不会污染上下文窗口。触发后，场景路由器每次仅按需读取 **1–2 份**匹配的深度参考手册。

<p align="center">
  <img src="assets/architecture-map.svg" alt="渐进式披露架构图" width="100%" />
</p>

### 7 份按需参考手册一览

| 模块 | 文件 | 核心方法论与交付物 |
|---|---|---|
| **01. 启动与章程** | [`01-kickoff-and-charter.md`](skills/consulting-pm-toolkit/references/01-kickoff-and-charter.md) | 6 模块启动会、1 页项目章程、`In Scope / Out of Scope` 双栏边界、Dummy Deliverable 以终为始倒推法、团队协作规范 |
| **02. 状态与治理** | [`02-status-and-governance.md`](skills/consulting-pm-toolkit/references/02-status-and-governance.md) | 1 页 RAG 仪表盘（时间/成本/质量范围）、OKR 追踪、Budget/AC/EAC 预算偏差、Parking Lot 停车场、结项复盘报告 |
| **03. 干系人与风险** | [`03-stakeholders-and-risks.md`](skills/consulting-pm-toolkit/references/03-stakeholders-and-risks.md) | 干系人登记册、影响力 × 受影响程度四象限、4 种沟通风格、严格单 `A` RACI 矩阵、沟通计划、5×5 风险评估与缓解矩阵 |
| **04. 研讨会与会议** | [`04-workshops-and-meetings.md`](skills/consulting-pm-toolkit/references/04-workshops-and-meetings.md) | 会议五步法、12 维假设验证工作坊、数据驱动/共创研讨会、SCQ 与金字塔演练、13 套标准会议议程库 |
| **05. 高管与董事会** | [`05-executive-and-board.md`](skills/consulting-pm-toolkit/references/05-executive-and-board.md) | Sounding Board / SteerCo / 董事会分层打法、3 类执行摘要结构、季度董事会财务驾驶舱（SaaS/传统业务）、决策 Working Session |
| **06. 运营台账规范** | [`06-tracking-schemas.md`](skills/consulting-pm-toolkit/references/06-tracking-schemas.md) | 11 套运营台账标准字段（活动清单、假设日志、变更日志、数据请求、预算、供应商评估、复盘反馈）+ 2 套文档模板 |
| **07. 叙事与质检** | [`07-storyline-and-qa.md`](skills/consulting-pm-toolkit/references/07-storyline-and-qa.md) | 金字塔原理、Action Titles 口播检验法、纯标题故事线测试、单页单信息法则、内容与排版双层 Checklist |

---

## 推荐尝试的 Prompt

> **项目启动与范围界定**  
> *"帮我为期 16 周的 ERP 迁移项目起草 1 页项目章程和启动会大纲，涉及财务、供应链与 IT 三个部门，必须明确写出 Out of Scope 边界。"*

> **延期危机与高层升级**  
> *"供应商 API 延期 2 周，危及 Q3 上线。请把这些零散记录整理成 1 页 RED 状态的指导委员会汇报，给出 3 套恢复方案及明确决策诉求。"*

> **干系人与风险治理**  
> *"为我们的 B2B 自助入驻上线项目梳理前 10 位干系人的权力-影响矩阵、RACI 分工表，并用 5×5 矩阵评估前 6 项核心风险及缓解措施。"*

> **工作坊设计**  
> *"设计一场 2 小时的 12 维假设验证工作坊议程，用来检验我们新企业版定价策略的风险假设，包含引导规则与时间分配。"*

---

## 一键生成 13 套项目台账（CLI 工具）

内置 Python 脚本支持一键生成 **CSV**、**Markdown** 或带表头样式的 **Excel (`.xlsx`)** 项目台账（CSV/Markdown 零外部依赖；`.xlsx` 需安装 `openpyxl`）：

```bash
# 生成全周期 11 套运营台账 + 2 套文档模板（CSV + Markdown）
python skills/consulting-pm-toolkit/scripts/generate_trackers.py \
  --project "Apollo项目" --phase all --format csv --out ./apollo-trackers

# 仅生成执行阶段（Execute）的带样式 Excel 台账
python skills/consulting-pm-toolkit/scripts/generate_trackers.py \
  --project "Apollo项目" --phase execute --format xlsx --out ./apollo-xlsx
```

---

## 五语言支持

- **多语言文档**：提供 [English](README.md) · [简体中文](README.zh-CN.md) · [Français](README.fr.md) · [한국어](README.ko.md) · [日本語](README.ja.md) 五种语言版本。
- **原生语言输出**：用任何语言向 Agent 提问，Skill 会自动使用对应语言产出咨询级交付物，同时保留清晰规范的专业术语。

---

## 📊 项目统计

<div align="center">

<p>
  <a href="https://github.com/cecilyin147-hub/consulting-pm-toolkit/stargazers"><img src="https://img.shields.io/github/stars/cecilyin147-hub/consulting-pm-toolkit?style=flat-square&color=1B365D" alt="GitHub Stars"/></a>
  <a href="https://github.com/cecilyin147-hub/consulting-pm-toolkit/network/members"><img src="https://img.shields.io/github/forks/cecilyin147-hub/consulting-pm-toolkit?style=flat-square&color=1B365D" alt="GitHub Forks"/></a>
  <a href="https://github.com/cecilyin147-hub/consulting-pm-toolkit/issues"><img src="https://img.shields.io/github/issues/cecilyin147-hub/consulting-pm-toolkit?style=flat-square&color=4A4843" alt="GitHub Issues"/></a>
  <a href="https://github.com/cecilyin147-hub/consulting-pm-toolkit/commits/main"><img src="https://img.shields.io/github/last-commit/cecilyin147-hub/consulting-pm-toolkit?style=flat-square&color=166534" alt="Last Commit"/></a>
  <img src="https://img.shields.io/github/repo-size/cecilyin147-hub/consulting-pm-toolkit?style=flat-square&color=4A4843" alt="Repo Size"/>
</p>

<a href="https://www.star-history.com/#cecilyin147-hub/consulting-pm-toolkit&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=cecilyin147-hub/consulting-pm-toolkit&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=cecilyin147-hub/consulting-pm-toolkit&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=cecilyin147-hub/consulting-pm-toolkit&type=Date" width="100%" />
  </picture>
</a>

</div>

---

## 🎁 欢迎打赏

如果 **Consulting PM Toolkit** 帮你省下了大量项目规划与高层汇报的时间，欢迎点一个免费的 **Star**，或通过 **微信赞赏（国内）** / **Patreon（海外）** 请 Cecil 喝杯咖啡，助力持续打磨开源工具包！

<div align="center">

| 🇨🇳 国内 · 微信赞赏（Cecil） | 🌍 海外 · Patreon |
| :---: | :---: |
| <img src="assets/wechat-reward.jpg" alt="微信赞赏码 - Cecil" width="200" /><br/>*微信扫一扫，请作者喝杯咖啡* ☕ | <a href="https://www.patreon.com/c/cecilyin"><img src="https://img.shields.io/badge/Become_a_Patron-Patreon-FF424D?style=for-the-badge&logo=patreon&logoColor=white" alt="在 Patreon 上支持 Cecil"/></a><br/><br/>[patreon.com/c/cecilyin](https://www.patreon.com/c/cecilyin)<br/><br/>*支持海外信用卡 / PayPal 赞助* ☕ |

</div>

---

## 贡献与开源协议

欢迎提交 Issue 与 PR！请保持 `SKILL.md` 精简（< 120 行），将详细蓝图放入 `references/`，并在提交前通过真实高压场景验证。

本项目采用 [MIT 协议](LICENSE) 开源。
