---
name: moai-adk-guide
description: MoAI-ADK(Modu-AI Agentic Development Kit) 소개 및 활용 가이드. Claude Code용 AI 개발 환경 풀패키지로 24개 에이전트 + 47개 스킬이 SPEC → TDD/DDD → PR까지 자동화. 사용자가 "MoAI", "moai-adk", "하네스 엔지니어링", "/moai plan/run/sync/design" 등을 언급하거나 SPEC 기반 자동 개발·다중 에이전트 협업·자율 웹 제작 방법을 물을 때 사용.
---

# MoAI-ADK 가이드

## 한줄 요약
**Claude Code용 AI 개발 환경 풀패키지** — 24개 에이전트 + 47개 스킬이 협업해서 SPEC → TDD/DDD 구현 → 동기화·PR까지 자동화. modu-ai 팀(한국) 개발, v1.0.0 정식 출시.

- 공식 저장소: https://github.com/modu-ai/moai-adk
- 한국어 문서: https://github.com/modu-ai/moai-adk/blob/main/README.ko.md
- 공식 사이트: https://adk.mo.ai.kr
- Discord: https://discord.gg/Z7E7Mdc5aN

## 핵심 철학
"하네스 엔지니어링" — 코드를 직접 짜는 대신 **AI 에이전트가 일할 환경**(SPEC, 품질 게이트, 피드백 루프)을 설계한다. 목표는 빠른 생산성이 아니라 **코드 품질**.

## 구성 요소
- **24 에이전트**: Manager(8) / Expert(8) / Builder(3) / Evaluator(2) / Agency(6)
- **47 스킬**: Foundation · Workflow · Domain · Format · Platform · Library 6레이어, 3단계 프로그레시브 디스클로저로 토큰 효율화
- **이중 실행 모드**: Agent Teams(병렬) ↔ Sub-Agent(순차) — 복잡도 자동 판별
- **Go 단일 바이너리**: 의존성 0, 시작 ~5ms (Python판 대비 약 160배)
- **18개 언어 + 27개 Claude Code 훅** 통합

## 핵심 워크플로우
```
/moai plan         → EARS 형식 SPEC 작성
/moai run SPEC-X   → TDD(신규) or DDD(레거시) 자동 구현
/moai sync         → 문서 동기화 + PR 생성
/moai design       → 클라 인터뷰부터 Next.js+Tailwind 자율 웹 제작
/moai project      → 프로젝트 문서 생성
```

## 품질 기준 — TRUST 5
- **T**ested: 커버리지 85%↑
- **R**eadable: 명명 / 스타일
- **U**nified: 포맷팅 일관성
- **S**ecured: 보안 스캔
- **T**rackable: SPEC ↔ 코드 추적

## 자동 방법론 선택
- **TDD** (기본): 신규 프로젝트 또는 테스트 커버리지 ≥ 10%
  - RED → GREEN → REFACTOR
- **DDD**: 기존 프로젝트 + 테스트 커버리지 < 10%
  - ANALYZE → PRESERVE → IMPROVE

## 차별 포인트
1. **Ralph Engine** — LSP + AST-grep 기반 자율 에러 수정 (최대 100회 루프)
2. **@MX 태그 시스템** — 모든 코드에 태그 X, "가장 중요한 코드만" 마킹
   - `@MX:ANCHOR` (fan_in ≥ 3) / `@MX:WARN` (위험 패턴) / `@MX:NOTE` (비즈니스 규칙)
3. **Design System** — Builder ↔ Evaluator GAN 루프로 자율 웹 제작 (최대 5라운드)
4. **요금제 적응형 모델 배분**:
   - High ($200/월): Opus 16 / Sonnet 5 / Haiku 3
   - Medium ($100/월): Opus 3 / Sonnet 17 / Haiku 4
   - Low (Plus $20/월): Sonnet 13 / Haiku 11 (Opus 미포함)
5. **Claude × GLM 멀티 LLM** — Claude 리더 + GLM 워커
6. **자기학습** — 에이전트가 수정사항에서 교훈 캡처, 메모리 지속

## 잘 맞는 케이스
1. **신규 프로젝트 0→1** — 백엔드 API, CLI, 마이크로서비스
2. **레거시 리팩터링** (테스트 < 10%) — DDD 자동 전환
3. **랜딩페이지/웹사이트 자율 제작** — `/moai design`
4. **복합 기능 병렬 개발** — Agent Teams 모드
5. **품질 게이트 강제** — TRUST 5 자동 적용
6. **Claude Code Max/Pro 풀활용** — 모델 자동 배분

## 안 맞는 케이스
- 일회성 스크립트, 단순 버그 픽스 (오버엔지니어링)
- 기존 워크플로 정착된 팀 (학습 비용 > 이득)
- Claude Code 안 쓰는 환경
- 실험·프로토타입 (SPEC 작성 부담)

## 설치
```bash
# macOS / Linux / WSL
curl -fsSL https://raw.githubusercontent.com/modu-ai/moai-adk/main/install.sh | bash

# 프로젝트 초기화 (언어/프레임워크/방법론 자동 감지)
moai init my-project

# Claude Code에서 시작
/moai project
/moai plan "기능 설명"
/moai run SPEC-X
```

## 비유로 이해하기
- 일반 Claude Code = **혼자 일하는 시니어 개발자**
- MoAI-ADK = **PM + 시니어 + 보안 + QA + 디자이너 팀**

## 사용 시 지침
- 사용자가 MoAI-ADK 도입을 검토할 때는 현재 프로젝트의 (1) 테스트 커버리지, (2) Claude Code 사용 여부, (3) 프로젝트 규모를 먼저 확인할 것.
- "MoAI 적용해줘" 같은 요청에는 무작정 `moai init` 하지 말고, 위 항목 점검 후 도입 가치 판단부터 제안.
- 워크플로 명령(`/moai plan`, `/moai run`, `/moai sync`)은 MoAI-ADK가 설치된 환경에서만 동작 — 미설치 시 설치 안내 우선.
