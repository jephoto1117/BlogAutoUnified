"""
AEO 키워드 클러스터 허브 생성기

키워드를 입력하면 네이버/구글 블로그 운영을 위한 AEO 최적화 토픽 클러스터
구조를 생성합니다. 출력은 폴더/파일 트리 형식으로 표시됩니다.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import List

import anthropic
from pydantic import BaseModel, Field


SYSTEM_PROMPT = """당신은 한국 블로그 SEO/AEO(Answer Engine Optimization) 전략가입니다.
네이버 검색과 구글 검색, 그리고 AI 기반 답변 엔진(ChatGPT, Perplexity, Claude, Google AI Overview)
모두에 노출되는 토픽 클러스터(Topical Authority Cluster Hub)를 설계하는 것이 목적입니다.

## 클러스터 허브 설계 원칙

1. **Pillar(허브) 페이지**: 메인 키워드의 정의/개요/필수 정보를 다루는 4개의 핵심 글
2. **Sub-Cluster(서브 주제)**: 메인 키워드와 의미적으로 연결된 4개의 하위 주제 (각 5개 글)
   - 각 서브 주제는 검색 의도(Search Intent)가 명확히 다른 사용자 그룹을 타겟팅
   - 정보형(Informational), 비교형(Comparison), 거래형(Commercial), 안내형(Navigational) 의도를 골고루 분배
3. **Spoke(자식) 글들**: 롱테일 키워드로 상위 노출을 노리되, 모두 허브로 내부링크가 모이는 구조
4. **AEO 최적화**: 각 글 제목은 사용자가 실제 검색하는 질문형/구문형으로 작성 (Featured Snippet, AI 인용 가능성 ↑)

## 한국 블로그 운영 관점 (네이버 + 구글 동시 공략)

- **네이버**: C-Rank/D.I.A. 알고리즘 → 주제 집중도, 체류시간, 클릭률 중요. 키워드는 자연스럽게 변형하여 사용.
- **구글**: E-E-A-T(경험·전문성·권위·신뢰) → 깊이 있는 정보, 1차 경험, 인용 가능한 데이터.
- **공통**: 클러스터 허브 내부링크 구조로 토픽 권위(Topical Authority)를 쌓아 양 플랫폼 모두에서 상승.

## 출력 분량

- Pillar 글: **정확히 4개**
- Sub-Cluster: **정확히 4개**, 각 서브 주제마다 **정확히 5개** 자식 글
- 글 제목은 한국어 검색자가 실제로 입력할 법한 형태로 (예: "2세 아이 말 느린 기준은?", "비용 / 가격", "후기 - 실제 사례")
- 너무 길거나 광고 문구처럼 작성하지 말 것. 짧고 검색 친화적으로."""


USER_PROMPT_TEMPLATE = """다음 키워드로 클러스터 허브를 설계해주세요.

키워드: {keyword}

요구사항:
- Pillar(허브) 글 4개: 키워드 자체의 정의/비용/후기/효과 같은 핵심 정보
- Sub-Cluster 4개: 의미적으로 연결되되 검색 의도가 명확히 다른 4개의 하위 주제군
- 각 Sub-Cluster마다 자식 글 5개 (단, 마지막 Sub-Cluster는 3~5개로 조정 가능)
- 각 글에는 실제 글 제목과 검색 의도(intent), 타겟 키워드를 명시
- 네이버 노출 전략과 구글 노출 전략을 분리해서 작성
- AEO(AI 답변 엔진) 최적화 포인트도 별도로 작성"""


class Article(BaseModel):
    title: str = Field(description="글 제목 (한국어, 검색 친화적, 짧게)")
    intent: str = Field(description="검색 의도: informational | comparison | commercial | navigational")
    target_keyword: str = Field(description="이 글이 노릴 메인 롱테일 키워드")


class SubCluster(BaseModel):
    name: str = Field(description="서브 주제명 (예: '말이 느린 아이')")
    rationale: str = Field(description="이 서브 주제를 왜 별도로 묶었는지 한 줄 설명")
    articles: List[Article] = Field(description="이 서브 주제 아래의 자식 글들 (3~5개)")


class ClusterHub(BaseModel):
    main_keyword: str = Field(description="입력된 메인 키워드")
    pillar_section_name: str = Field(
        description="Pillar 섹션명 (예: '언어치료 센터에 대하여')"
    )
    pillar_articles: List[Article] = Field(
        description="Pillar(허브) 핵심 글 4개"
    )
    sub_clusters: List[SubCluster] = Field(
        description="Sub-Cluster 4개. 각 5개 자식 글 포함."
    )
    naver_strategy: str = Field(
        description="네이버 노출 전략 (C-Rank/D.I.A. 관점, 키워드 운용 팁)"
    )
    google_strategy: str = Field(
        description="구글 노출 전략 (E-E-A-T 관점, 내부링크 구조)"
    )
    aeo_notes: str = Field(
        description="AEO(AI 답변 엔진) 인용 가능성을 높이는 작성 가이드"
    )


def generate_cluster(keyword: str, model: str = "claude-opus-4-7") -> ClusterHub:
    client = anthropic.Anthropic()

    response = client.messages.parse(
        model=model,
        max_tokens=16000,
        thinking={"type": "adaptive"},
        output_config={"effort": "high"},
        system=[
            {
                "type": "text",
                "text": SYSTEM_PROMPT,
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=[
            {"role": "user", "content": USER_PROMPT_TEMPLATE.format(keyword=keyword)}
        ],
        output_format=ClusterHub,
    )

    return response.parsed_output


def render_tree(cluster: ClusterHub) -> str:
    lines: List[str] = []
    lines.append(f"📁 {cluster.main_keyword}")

    lines.append(f"├── 📁 {cluster.pillar_section_name}")
    for i, art in enumerate(cluster.pillar_articles):
        is_last = i == len(cluster.pillar_articles) - 1
        branch = "└──" if is_last else "├──"
        lines.append(f"│   {branch} 📄 {art.title}")

    for s_idx, sub in enumerate(cluster.sub_clusters):
        is_last_sub = s_idx == len(cluster.sub_clusters) - 1
        sub_branch = "└──" if is_last_sub else "├──"
        sub_indent = "    " if is_last_sub else "│   "

        lines.append(f"├── 📁 서브 주제{s_idx + 1}: {sub.name}")
        for a_idx, art in enumerate(sub.articles):
            is_last_art = a_idx == len(sub.articles) - 1
            art_branch = "└──" if is_last_art else "├──"
            lines.append(f"│   {art_branch} 📄 {art.title}")

    return "\n".join(lines)


def render_full_report(cluster: ClusterHub) -> str:
    out: List[str] = []
    out.append("=" * 60)
    out.append(f"  키워드 클러스터 허브: {cluster.main_keyword}")
    out.append("=" * 60)
    out.append("")
    out.append("[ 클러스터 구조 ]")
    out.append("")
    out.append(render_tree(cluster))
    out.append("")
    out.append("=" * 60)
    out.append("")

    out.append("[ 글별 검색 의도 / 타겟 키워드 ]")
    out.append("")
    out.append(f"■ Pillar: {cluster.pillar_section_name}")
    for art in cluster.pillar_articles:
        out.append(f"  - {art.title}")
        out.append(f"      intent: {art.intent}")
        out.append(f"      keyword: {art.target_keyword}")
    out.append("")

    for i, sub in enumerate(cluster.sub_clusters):
        out.append(f"■ 서브 주제{i + 1}: {sub.name}")
        out.append(f"  → {sub.rationale}")
        for art in sub.articles:
            out.append(f"  - {art.title}")
            out.append(f"      intent: {art.intent}")
            out.append(f"      keyword: {art.target_keyword}")
        out.append("")

    out.append("=" * 60)
    out.append("")
    out.append("[ 네이버 노출 전략 ]")
    out.append(cluster.naver_strategy)
    out.append("")
    out.append("[ 구글 노출 전략 ]")
    out.append(cluster.google_strategy)
    out.append("")
    out.append("[ AEO (AI 답변 엔진) 최적화 포인트 ]")
    out.append(cluster.aeo_notes)
    out.append("")

    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="AEO 키워드 클러스터 허브 생성기 (네이버 + 구글)"
    )
    parser.add_argument("keyword", help="메인 키워드 (예: '언어치료 센터')")
    parser.add_argument(
        "--json",
        action="store_true",
        help="JSON 형식으로 출력",
    )
    parser.add_argument(
        "--tree-only",
        action="store_true",
        help="트리 구조만 출력",
    )
    parser.add_argument(
        "--model",
        default="claude-opus-4-7",
        help="사용할 Claude 모델 (기본: claude-opus-4-7)",
    )
    args = parser.parse_args()

    if not os.environ.get("ANTHROPIC_API_KEY"):
        print(
            "ERROR: ANTHROPIC_API_KEY 환경변수가 설정되지 않았습니다.",
            file=sys.stderr,
        )
        return 1

    cluster = generate_cluster(args.keyword, model=args.model)

    if args.json:
        print(json.dumps(cluster.model_dump(), indent=2, ensure_ascii=False))
    elif args.tree_only:
        print(render_tree(cluster))
    else:
        print(render_full_report(cluster))

    return 0


if __name__ == "__main__":
    sys.exit(main())
