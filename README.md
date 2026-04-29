# BlogAutoUnified

AEO(Answer Engine Optimization) 알고리즘 형성을 위한 **키워드 클러스터 허브 생성기**.
키워드를 입력하면 네이버/구글 블로그 운영을 위한 토픽 클러스터(Topical Authority) 구조를
폴더/파일 트리 형식으로 자동 설계합니다.

## 무엇을 만들어주나?

입력: 키워드 한 단어 (예: `언어치료 센터`)

출력:

```
📁 언어치료 센터
├── 📁 언어치료 센터에 대하여
│   ├── 📄 언어치료 언제 시작해야 하나
│   ├── 📄 언어치료 비용 / 가격
│   ├── 📄 후기 / 실제 사례
│   └── 📄 언어치료 효과 / 기간
├── 📁 서브 주제1: 말이 느린 아이
│   ├── 📄 2세 / 3세 / 4세 말 느린 기준
│   ├── 📄 또래보다 말이 느린 이유
│   ...
```

각 글에 대해:
- 검색 의도 (informational / comparison / commercial / navigational)
- 타겟 롱테일 키워드
- 네이버(C-Rank/D.I.A.) 노출 전략
- 구글(E-E-A-T) 노출 전략
- AEO(AI 답변 엔진) 인용 가능성을 높이는 작성 가이드

## 설치

```bash
pip install -r requirements.txt
cp .env.example .env  # ANTHROPIC_API_KEY 입력
export ANTHROPIC_API_KEY=...
```

## 사용법

```bash
# 기본 (전체 리포트 + 트리 + 전략)
python cluster_hub.py "언어치료 센터"

# 트리 구조만
python cluster_hub.py "언어치료 센터" --tree-only

# JSON 출력 (자동화 파이프라인용)
python cluster_hub.py "언어치료 센터" --json
```

## 동작 원리

- Claude Opus 4.7 + 적응형 사고(adaptive thinking) + 구조화 출력(structured outputs)
- 시스템 프롬프트는 프롬프트 캐싱으로 반복 호출 시 비용 절감
- Pydantic 스키마로 출력 형식을 강제 → 항상 동일한 트리 구조 보장

## 파일

- `cluster_hub.py` — CLI 진입점, Claude API 호출, 트리 렌더링
- `requirements.txt` — `anthropic`, `pydantic`
- `.env.example` — API 키 템플릿
