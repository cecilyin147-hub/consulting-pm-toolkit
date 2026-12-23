<div align="center">

[English](README.md) · [简体中文](README.zh-CN.md) · [Français](README.fr.md) · **한국어** · [日本語](README.ja.md)

<br/>

<img src="assets/hero-banner.svg" alt="Consulting PM Toolkit — 에디토리얼 배너" width="100%" />

<br/>

# Consulting PM Toolkit

**Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI, Antigravity를 위한 이사회 보고 수준의 프로젝트 관리 에이전트 스킬.**  
9가지 MBB 핵심 원칙 · 7개 온디맨드 플레이북 · 13종 운영 트래커 CLI · 뻔한 AI 요약문 제거.

<p>
  <a href="https://agentskills.io/specification"><img src="https://img.shields.io/badge/Agent_Skills-Open_Spec-1B365D?style=flat-square" alt="Agent Skills Open Spec"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-166534?style=flat-square" alt="MIT License"/></a>
  <img src="https://img.shields.io/badge/Playbooks-7_온디맨드-4A4843?style=flat-square" alt="7 Playbooks"/>
  <img src="https://img.shields.io/badge/Trackers-13_CLI_템플릿-4A4843?style=flat-square" alt="13 CLI Templates"/>
  <img src="https://img.shields.io/badge/Languages-EN_|_ZH_|_FR_|_KO_|_JA-1B365D?style=flat-square" alt="5 Languages"/>
  <a href="https://www.patreon.com/c/cecilyin"><img src="https://img.shields.io/badge/Patreon-Cecil_후원하기-FF424D?style=flat-square&logo=patreon&logoColor=white" alt="Patreon 후원"/></a>
</p>

```bash
npx skills add cecilyin147-hub/consulting-pm-toolkit
```

</div>

---

## 왜 이 스킬이 필요한가

일반 AI에게 프로젝트 계획서나 경영진 보고서를 요청하면 대개 형식적인 문장만 돌아옵니다. 추상적인 제목(*"프로젝트 현황"*), 최종 산출물과 무관한 작업 나열, 누락된 `Out of Scope` 경계, 본문 속에 묻힌 일정 지연, 담당자와 마감일이 빠진 추상적 결론이 반복됩니다.

**Consulting PM Toolkit**은 글로벌 전략 컨설팅(MBB)의 프로젝트 거버넌스 규율을 **점진적 공개(Progressive Disclosure)** 구조의 오픈소스 에이전트 스킬로 구현했습니다. 모든 프로젝트 헌장, RAG 대시보드, RACI 매트릭스, 워크숍 설계안, 이사회 보고서를 **경영진 의사결정 중심**으로 전환합니다.

<p align="center">
  <img src="assets/before-after.svg" alt="스킬 적용 전후 비교" width="100%" />
</p>

---

## 실제 산출물 미리보기: 1페이지 임원 보고용 RAG 대시보드

압박 상황(*"벤더 API가 2주 지연되었는데, VP는 나쁜 소식을 싫어하고 2시간 뒤 SteerCo 회의가 있음"*)에서도 리스크를 숨기지 않고, `[확인 필요 가정]`을 상단에 명시한 뒤 3가지 대안과 추천안을 수치로 비교하고 `Action | Owner | Due Date`로 마무리합니다.

<p align="center">
  <img src="assets/rag-dashboard-preview.svg" alt="1페이지 RAG 상태 대시보드 예시" width="100%" />
</p>

---

## 설치 방법

### 한 줄 설치 (권장)

```bash
npx skills add cecilyin147-hub/consulting-pm-toolkit
```

<details>
<summary><strong>에이전트 호스트별 수동 설치 (Claude Code, Cursor, Codex, Copilot, Gemini CLI, Antigravity)</strong></summary>

```bash
git clone https://github.com/cecilyin147-hub/consulting-pm-toolkit.git
```

| 에이전트 호스트 | 설치 경로 | 명령어 |
|---|---|---|
| **Claude Code** | `~/.claude/skills/` | `cp -r consulting-pm-toolkit/skills/consulting-pm-toolkit ~/.claude/skills/` |
| **Codex / Gemini CLI / Copilot / Antigravity** | `~/.agents/skills/` | `mkdir -p ~/.agents/skills && cp -r consulting-pm-toolkit/skills/consulting-pm-toolkit ~/.agents/skills/` |
| **Cursor / 프로젝트 로컬** | `.agents/skills/` | `mkdir -p .agents/skills && cp -r consulting-pm-toolkit/skills/consulting-pm-toolkit .agents/skills/` |

</details>

---

## 점진적 공개 아키텍처 (저토큰 설계)

진입 파일 `SKILL.md`는 **95줄 이내**로 유지되어 컨텍스트 낭비를 막습니다. 작업이 트리거되면 라우터가 현재 요청에 꼭 필요한 **1~2개의 플레이북만** 선택적으로 불러옵니다.

<p align="center">
  <img src="assets/architecture-map.svg" alt="점진적 공개 아키텍처" width="100%" />
</p>

### 7개 온디맨드 플레이북 구성

| 모듈 | 파일 | 핵심 프레임워크 및 산출물 |
|---|---|---|
| **01. 킥오프 & 헌장** | [`01-kickoff-and-charter.md`](skills/consulting-pm-toolkit/references/01-kickoff-and-charter.md) | 6단계 킥오프 구성, 1페이지 프로젝트 헌장, `In / Out of Scope` 경계 합의, Dummy Deliverable 역산 플래닝, 팀 협업 규칙 |
| **02. 현황 & 거버넌스** | [`02-status-and-governance.md`](skills/consulting-pm-toolkit/references/02-status-and-governance.md) | 1페이지 RAG 대시보드(일정/예산/품질·범위), OKR 트래커, Budget/AC/EAC 편차 분석, Parking Lot, 종료 회고 보고서 |
| **03. 이해관계자 & 리스크** | [`03-stakeholders-and-risks.md`](skills/consulting-pm-toolkit/references/03-stakeholders-and-risks.md) | 이해관계자 등록부, 영향력 × 파급도 매트릭스, 커뮤니케이션 스타일 매핑, 단일 `A` 원칙 RACI, 5×5 리스크 평가·완화 매트릭스 |
| **04. 워크숍 & 회의** | [`04-workshops-and-meetings.md`](skills/consulting-pm-toolkit/references/04-workshops-and-meetings.md) | 5단계 회의 운영 규율, 12차원 가설 검증 워크숍, 데이터 기반·공동창출 워크숍, SCQ/피라미드 실습, 13종 표준 회의 아젠다 |
| **05. 임원 & 이사회 보고** | [`05-executive-and-board.md`](skills/consulting-pm-toolkit/references/05-executive-and-board.md) | Sounding Board / SteerCo / 이사회별 전략, 3가지 Executive Summary 패턴, 분기 이사회 재무 콕핏, 의사결정 Working Session |
| **06. 운영 트래커 스키마** | [`06-tracking-schemas.md`](skills/consulting-pm-toolkit/references/06-tracking-schemas.md) | 11종 운영 로그 표준 컬럼(액티비티, 가설, 변경, 데이터 요청, 예산, 벤더 평가, 피드백) + 2종 서술형 문서 템플릿 |
| **07. 스토리라인 & QA** | [`07-storyline-and-qa.md`](skills/consulting-pm-toolkit/references/07-storyline-and-qa.md) | 피라미드 원칙, Action Titles(보이스오버 테스트), 제목만으로 스토리라인 검증, 1슬라이드 1메시지, 콘텐츠·포맷 QA 체크리스트 |

---

## 활용 프롬프트 예시

> **킥오프 & 범위 정의**  
> *"재무, SCM, IT가 참여하는 16주 ERP 마이그레이션 프로젝트의 1페이지 헌장과 킥오프 덱 초안을 작성해 줘. Out of Scope 항목을 구체적으로 명시해 줘."*

> **위기 상황 임원 보고**  
> *"벤더 API가 2주 지연되어 Q3 오픈이 위태로워. 아래 메모를 바탕으로 3가지 복구 대안과 명확한 의사결정 요청이 담긴 1페이지 RED SteerCo 보고서를 작성해 줘."*

> **이해관계자 & 리스크 거버넌스**  
> *"B2B 셀프 온보딩 포털 런칭을 위해 핵심 이해관계자 10명을 영향력 × 파급도 매트릭스에 배치하고, RACI 표와 5×5 상위 리스크 6개를 정리해 줘."*

> **워크숍 설계**  
> *"신규 엔터프라이즈 요금제의 핵심 가설을 검증하는 2시간짜리 12차원 가설 검증 워크숍 아젠다와 진행 규칙을 설계해 줘."*

---

## CLI 트래커 자동 생성기 (한 번에 13개 파일 생성)

터미널 명령어 한 줄로 바로 쓸 수 있는 **CSV**, **Markdown**, 서식이 적용된 **Excel(`.xlsx`)** 트래커 세트를 생성합니다 (CSV/Markdown은 외부 패키지 불필요, `.xlsx`는 `openpyxl` 선택 설치):

```bash
# 전체 11개 운영 로그 + 2개 문서 템플릿 생성
python skills/consulting-pm-toolkit/scripts/generate_trackers.py \
  --project "Apollo 프로젝트" --phase all --format csv --out ./apollo-trackers

# 실행(Execute) 단계용 서식 적용 Excel(.xlsx) 파일만 생성
python skills/consulting-pm-toolkit/scripts/generate_trackers.py \
  --project "Apollo 프로젝트" --phase execute --format xlsx --out ./apollo-xlsx
```

---

## 5개 국어 지원

- **다국어 문서:** [English](README.md) · [简体中文](README.zh-CN.md) · [Français](README.fr.md) · [한국어](README.ko.md) · [日本語](README.ja.md)
- **네이티브 산출물:** 한국어 등 원하는 언어로 프롬프트를 입력하면 해당 언어로 컨설팅 수준의 산출물을 자동 생성합니다.

---

## 📊 프로젝트 통계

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

## 🎁 프로젝트 후원하기

**Consulting PM Toolkit**이 프로젝트 기획과 임원 보고 준비 시간을 줄여 주었다면, 저장소에 **Star**를 눌러 주시거나 **Patreon**(글로벌) 또는 **WeChat**(중국)으로 Cecil을 응원해 주세요!

<div align="center">

| 🌍 글로벌 · Patreon | 🇨🇳 중국 · WeChat 후원 |
| :---: | :---: |
| <a href="https://www.patreon.com/c/cecilyin"><img src="https://img.shields.io/badge/Become_a_Patron-Patreon-FF424D?style=for-the-badge&logo=patreon&logoColor=white" alt="Patreon에서 후원하기"/></a><br/><br/>[patreon.com/c/cecilyin](https://www.patreon.com/c/cecilyin)<br/><br/>*해외 카드 / PayPal 후원 가능* ☕ | <img src="assets/wechat-reward.jpg" alt="WeChat 후원 코드 - Cecil" width="200" /><br/>*WeChat으로 스캔하여 커피 한 잔 응원하기* ☕ |

</div>

---

## 기여 및 라이선스

PR과 이슈 제안을 환영합니다. `SKILL.md`는 120줄 이하로 간결하게 유지하고, 상세 가이드는 `references/`에 배치한 뒤 압박 시나리오로 검증해 주세요.

[MIT License](LICENSE)로 배포됩니다.
