<div align="center">

[English](README.md) · [简体中文](README.zh-CN.md) · [Français](README.fr.md) · [한국어](README.ko.md) · **日本語**

<br/>

<img src="assets/hero-banner.svg" alt="Consulting PM Toolkit — エディトリアルバナー" width="100%" />

<br/>

# Consulting PM Toolkit

**Claude Code・Codex・Cursor・GitHub Copilot・Gemini CLI・Antigravity 向けの経営層報告グレード PM エージェントスキル。**  
9つのMBB原則 · 7つのオンデマンド・プレイブック · 13種の運用トラッカーCLI · ありきたりなAI定型文を排除。

<p>
  <a href="https://agentskills.io/specification"><img src="https://img.shields.io/badge/Agent_Skills-Open_Spec-1B365D?style=flat-square" alt="Agent Skills Open Spec"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-166534?style=flat-square" alt="MIT License"/></a>
  <img src="https://img.shields.io/badge/Playbooks-7_オンデマンド-4A4843?style=flat-square" alt="7 Playbooks"/>
  <img src="https://img.shields.io/badge/Trackers-13_CLIテンプレート-4A4843?style=flat-square" alt="13 CLI Templates"/>
  <img src="https://img.shields.io/badge/Languages-EN_|_ZH_|_FR_|_KO_|_JA-1B365D?style=flat-square" alt="5 Languages"/>
  <a href="https://www.patreon.com/c/cecilyin"><img src="https://img.shields.io/badge/Patreon-Cecil_を応援-FF424D?style=flat-square&logo=patreon&logoColor=white" alt="Patreon で応援"/></a>
</p>

```bash
npx skills add cecilyin147-hub/consulting-pm-toolkit
```

</div>

---

## なぜこのスキルが必要なのか

通常のAIにプロジェクト計画やステアリングコミッティ（SteerCo）報告を頼むと、当たり障りのない出力になりがちです。曖昧なラベル見出し（例：「進捗報告」）、最終成果物から逆算されていないタスク羅列、スコープ外（`Out of Scope`）の欠落、本文に埋もれた遅延リスク、そして担当者も期限もない結び。

**Consulting PM Toolkit** は、トップ戦略コンサルティング（MBB）のプロジェクト管理規律を**段階的開示（Progressive Disclosure）**型のオープンソース Agent Skill に凝縮しました。憲章、RAGダッシュボード、RACI、ワークショップ設計、取締役会資料のすべてを**経営意思決定に直結する品質**へ引き上げます。

<p align="center">
  <img src="assets/before-after.svg" alt="導入前後の出力比較" width="100%" />
</p>

---

## 出力サンプル：1ページ役員向け RAG ステータス報告

強いプレッシャー下（*「ベンダーAPIが2週間遅延。VPは悪い報告を嫌い、2時間後にSteerCoがある」*）でもリスクを隠さず、冒頭に `[確認すべき前提]` を明示し、定量比較付きの3案＋推奨案、`Out of Scope` の品質ガードレール、`Action | Owner | Due Date` まで一貫して出力します。

<p align="center">
  <img src="assets/rag-dashboard-preview.svg" alt="1ページ RAG ステータスダッシュボード例" width="100%" />
</p>

---

## インストール

### ワンライン導入（推奨）

```bash
npx skills add cecilyin147-hub/consulting-pm-toolkit
```

<details>
<summary><strong>エージェントホスト別の手動インストール（Claude Code / Cursor / Codex / Copilot / Gemini CLI / Antigravity）</strong></summary>

```bash
git clone https://github.com/cecilyin147-hub/consulting-pm-toolkit.git
```

| エージェントホスト | 配置先パス | コマンド |
|---|---|---|
| **Claude Code** | `~/.claude/skills/` | `cp -r consulting-pm-toolkit/skills/consulting-pm-toolkit ~/.claude/skills/` |
| **Codex / Gemini CLI / Copilot / Antigravity** | `~/.agents/skills/` | `mkdir -p ~/.agents/skills && cp -r consulting-pm-toolkit/skills/consulting-pm-toolkit ~/.agents/skills/` |
| **Cursor / プロジェクト単位** | `.agents/skills/` | `mkdir -p .agents/skills && cp -r consulting-pm-toolkit/skills/consulting-pm-toolkit .agents/skills/` |

</details>

---

## 段階的開示アーキテクチャ（省トークン設計）

エントリとなる `SKILL.md` は **95行以内** に抑え、コンテキスト消費を最小化。タスクに応じてルーターが該当する **1〜2本のプレイブックのみ** を動的に読み込みます。

<p align="center">
  <img src="assets/architecture-map.svg" alt="段階的開示アーキテクチャ図" width="100%" />
</p>

### 7つのオンデマンド・プレイブック一覧

| モジュール | ファイル | 主要フレームワーク・成果物 |
|---|---|---|
| **01. キックオフ & 憲章** | [`01-kickoff-and-charter.md`](skills/consulting-pm-toolkit/references/01-kickoff-and-charter.md) | 6構成キックオフ、1ページ憲章、`In / Out of Scope` 合意、ダミー成果物からの逆算計画、チーム運用ルール |
| **02. 進捗 & ガバナンス** | [`02-status-and-governance.md`](skills/consulting-pm-toolkit/references/02-status-and-governance.md) | 1ページRAGダッシュボード（スケジュール/予算/品質・範囲）、OKR管理、Budget/AC/EAC差異、パーキングロット、完了報告書 |
| **03. ステークホルダー & リスク** | [`03-stakeholders-and-risks.md`](skills/consulting-pm-toolkit/references/03-stakeholders-and-risks.md) | ステークホルダー台帳、影響力 × インパクト図、対話スタイル分類、単一 `A` 徹底のRACI、コミュニケーション計画、5×5リスク評価・軽減表 |
| **04. ワークショップ & 会議** | [`04-workshops-and-meetings.md`](skills/consulting-pm-toolkit/references/04-workshops-and-meetings.md) | 5ステップ会議運営、12次元仮説検証ワークショップ、データ駆動・共創ワークショップ、SCQ/ピラミッド演習、13種の標準会議アジェンダ |
| **05. 経営層 & 取締役会** | [`05-executive-and-board.md`](skills/consulting-pm-toolkit/references/05-executive-and-board.md) | Sounding Board / SteerCo / 取締役会の使い分け、3種のエグゼクティブサマリー、四半期ボード・コックピット、意思決定セッション |
| **06. 運用トラッカー設計** | [`06-tracking-schemas.md`](skills/consulting-pm-toolkit/references/06-tracking-schemas.md) | 11種の運用台帳スキーマ（タスク、仮説、変更管理、データ依頼、予算、ベンダー評価、振り返り）＋ 2種の議事録・総括テンプレート |
| **07. ストーリーライン & QA** | [`07-storyline-and-qa.md`](skills/consulting-pm-toolkit/references/07-storyline-and-qa.md) | ピラミッド原則、アクションタイトル（読み上げテスト）、見出し通読テスト、1スライド1メッセージ、内容・体裁QAチェックリスト |

---

## プロンプト例

> **キックオフ & スコープ定義**  
> *「経理・SCM・ITをまたぐ16週間のERP移行プロジェクト向けに、1ページ憲章とキックオフ構成案を作って。Out of Scope の境界を具体的に明記して。」*

> **遅延時のエスカレーション**  
> *「ベンダーAPIが2週間遅れ、Q3本番稼働が危うい。このメモから、3つのリカバリ案と明確な承認依頼を含む1ページの RED SteerCo 報告を作って。」*

> **ステークホルダー & リスク管理**  
> *「B2Bセルフオンボーディング導入に向け、主要ステークホルダー10名の影響力×インパクト整理、RACI表、5×5リスク上位6件と対策をまとめて。」*

> **ワークショップ設計**  
> *「新エンタープライズ料金プランの仮説を検証する2時間の12次元仮説検証ワークショップのアジェンダと進行ルールを設計して。」*

---

## CLI トラッカー自動生成（1コマンドで13ファイル出力）

そのまま実務で使える **CSV**、**Markdown**、書式付き **Excel（`.xlsx`）** の管理表一式を自動生成します（CSV/Markdownは外部依存なし、`.xlsx` は `openpyxl` 利用）：

```bash
# 全11種の管理表 + 2種のドキュメントテンプレートを一括生成
python skills/consulting-pm-toolkit/scripts/generate_trackers.py \
  --project "Project Apollo" --phase all --format csv --out ./apollo-trackers

# 実行フェーズ（Execute）のみ書式付き Excel (.xlsx) で生成
python skills/consulting-pm-toolkit/scripts/generate_trackers.py \
  --project "Project Apollo" --phase execute --format xlsx --out ./apollo-xlsx
```

---

## 5言語対応

- **ドキュメント：** [English](README.md) · [简体中文](README.zh-CN.md) · [Français](README.fr.md) · [한국어](README.ko.md) · [日本語](README.ja.md)
- **ネイティブ出力：** 日本語を含むどの言語で指示しても、コンサルティング品質の構造と専門用語を保ったまま自然に出力します。

---

## 📊 プロジェクト統計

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

## 🎁 プロジェクトを応援する

**Consulting PM Toolkit** がプロジェクト計画や経営層向け報告の準備時間短縮に役立ちましたら、リポジトリへの **Star** や、**Patreon**（海外）/ **WeChat**（中国）からのサポートで Cecil を応援していただけると嬉しいです！

<div align="center">

| 🌍 海外 · Patreon | 🇨🇳 中国 · WeChat 投げ銭 |
| :---: | :---: |
| <a href="https://www.patreon.com/c/cecilyin"><img src="https://img.shields.io/badge/Become_a_Patron-Patreon-FF424D?style=for-the-badge&logo=patreon&logoColor=white" alt="Patreon で応援する"/></a><br/><br/>[patreon.com/c/cecilyin](https://www.patreon.com/c/cecilyin)<br/><br/>*クレジットカード / PayPal でサポート可能* ☕ | <img src="assets/wechat-reward.jpg" alt="WeChat サポートコード - Cecil" width="200" /><br/>*WeChat でスキャンしてコーヒーを贈る* ☕ |

</div>

---

## コントリビューション & ライセンス

Issue・PR を歓迎します。`SKILL.md` は 120 行以内に保ち、詳細ガイドは `references/` へ分離したうえでプレッシャーシナリオによる検証を行ってください。

[MIT License](LICENSE) の下で公開しています。
