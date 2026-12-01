#!/usr/bin/env python3
"""Zero-dependency search CLI for the investing-skill knowledge base."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
INDEX_PATH = SKILL_ROOT / "references" / "kb_index.json"

CJK_RE = re.compile(r"[\u4e00-\u9fff]+")
ASCII_TOKEN_RE = re.compile(r"[a-zA-Z0-9_./+-]+")
EPISODE_QUERY_RE = re.compile(r"^p\d{1,3}$", re.IGNORECASE)

SYNONYMS: dict[str, tuple[str, ...]] = {
    "割肉": ("止损", "认赔", "砍仓"),
    "砍仓": ("止损", "割肉"),
    "收租": ("covered call", "sell put", "备兑", "权利金"),
    "备兑": ("covered call", "xyld", "qyld"),
    "买保险": ("protective put", "put", "保护性看跌"),
    "防暴跌": ("protective put", "collar", "领口", "止损"),
    "越跌越买": ("左侧", "分批", "金字塔"),
    "追涨": ("右侧", "突破", "新高"),
    "大盘": ("标普", "spy", "qqq", "道指", "纳指", "罗素"),
    "高管减持": ("form 4", "10b5-1", "内部人"),
    "打新": ("s-1", "ipo", "禁售期"),
    "招股书": ("s-1", "424b4", "ipo"),
    "科技股泡沫": ("ai泡沫", "货币化", "资本支出"),
    "定投": ("dca", "分批"),
    "均线": ("ma", "ema", "gmma", "bbi"),
    "缩表": ("加息", "美联储", "流动性"),
}


def expand_tokens(cleaned_query: str, base_tokens: list[str]) -> list[str]:
    """Expand query tokens with domain synonyms without duplicating."""
    expanded = list(base_tokens)
    lowered = cleaned_query.lower()
    for key, aliases in SYNONYMS.items():
        if key in lowered or key in base_tokens:
            for alias in aliases:
                for tok in tokenize(alias):
                    if tok not in expanded:
                        expanded.append(tok)
    return expanded


def tokenize(text: str) -> list[str]:
    """Extract normalized ASCII tokens and CJK unigrams/bigrams."""
    tokens: list[str] = []
    lowered = text.lower()
    for m in ASCII_TOKEN_RE.finditer(lowered):
        tok = m.group(0).strip(".,:;!?()[]{}\"'`")
        if tok:
            tokens.append(tok)
    for m in CJK_RE.finditer(lowered):
        seg = m.group(0)
        if len(seg) <= 2:
            tokens.append(seg)
        else:
            tokens.append(seg)
            for i in range(len(seg) - 1):
                tokens.append(seg[i : i + 2])
    return list(dict.fromkeys(tokens))


def score_section(sec: dict, query_lower: str, tokens: list[str], is_ep_query: bool) -> float:
    """Score a document section against the query."""
    heading_l = sec["heading"].lower()
    title_l = sec["doc_title"].lower()
    body_l = sec["text"].lower()
    tickers_l = {t.lower() for t in sec.get("tickers", [])}
    episodes_l = {e.lower() for e in sec.get("episodes", [])}
    tags_l = " ".join(sec.get("tags", [])).lower()

    score = 0.0
    if is_ep_query and query_lower in episodes_l:
        score += 35.0
    if query_lower in tickers_l:
        score += 25.0
    if query_lower in heading_l:
        score += 30.0
    if query_lower in title_l:
        score += 18.0
    if query_lower in tags_l:
        score += 16.0
    if query_lower in body_l:
        score += 12.0

    matched_tokens = 0
    for tok in tokens:
        hit = False
        if tok in episodes_l:
            score += 20.0
            hit = True
        if tok in tickers_l:
            score += 14.0
            hit = True
        if tok in heading_l:
            score += 8.0
            hit = True
        if tok in tags_l:
            score += 6.0
            hit = True
        if tok in title_l:
            score += 4.0
            hit = True
        cnt = body_l.count(tok)
        if cnt > 0:
            score += min(cnt, 5) * 1.5
            hit = True
        if hit:
            matched_tokens += 1

    if tokens and matched_tokens == 0:
        return 0.0
    if tokens:
        score *= 0.5 + 0.5 * (matched_tokens / len(tokens))
    return score


def score_episode(ep: dict, query_lower: str, tokens: list[str]) -> float:
    """Score an episode index entry against the query."""
    ep_id_l = ep["episode"].lower()
    title_l = ep["title"].lower()
    summary_l = ep["summary"].lower()

    score = 0.0
    if query_lower == ep_id_l:
        score += 120.0
    elif query_lower in title_l:
        score += 20.0
    elif query_lower in summary_l:
        score += 15.0

    matched_tokens = 0
    for tok in tokens:
        hit = False
        if tok == ep_id_l:
            score += 40.0
            hit = True
        if tok in title_l:
            score += 5.0
            hit = True
        if tok in summary_l:
            score += 4.0
            hit = True
        if hit:
            matched_tokens += 1

    if tokens and matched_tokens == 0:
        return 0.0
    return score


def search_kb(query: str, limit: int = 8, mode: str = "all") -> list[dict]:
    """Run search against prebuilt kb_index.json."""
    cleaned = query.strip()
    if not cleaned:
        return []

    kb = json.loads(INDEX_PATH.read_text(encoding="utf-8"))
    query_lower = cleaned.lower()
    base_tokens = tokenize(cleaned)
    if not base_tokens:
        return []
    tokens = expand_tokens(cleaned, base_tokens)
    is_ep_query = bool(EPISODE_QUERY_RE.match(cleaned))
    results: list[dict] = []

    if mode in ("all", "sections"):
        for sec in kb.get("sections", []):
            sc = score_section(sec, query_lower, tokens, is_ep_query)
            if sc > 0:
                results.append(
                    {
                        "kind": "section",
                        "score": round(sc, 2),
                        "path": sec["path"],
                        "doc_title": sec["doc_title"],
                        "heading": sec["heading"],
                        "start_line": sec["start_line"],
                        "end_line": sec["end_line"],
                        "episodes": sec.get("episodes", []),
                        "snippet": sec["summary"],
                    }
                )

    if mode in ("all", "episodes", "episode-lookup"):
        for ep in kb.get("episodes", []):
            if mode == "episode-lookup" and ep["episode"].lower() != query_lower:
                continue
            sc = score_episode(ep, query_lower, tokens)
            if sc > 0:
                results.append(
                    {
                        "kind": "episode",
                        "score": round(sc, 2),
                        "path": "references/INDEX.md",
                        "doc_title": "单期总索引",
                        "heading": f"{ep['episode']} ({ep['date']})",
                        "start_line": ep["line"],
                        "end_line": ep["line"],
                        "episodes": [ep["episode"]],
                        "snippet": f"{ep['title']} | {ep['summary']}".strip(" |"),
                    }
                )

    if mode == "episode-lookup":
        for sec in kb.get("sections", []):
            if query_lower in {e.lower() for e in sec.get("episodes", [])}:
                results.append(
                    {
                        "kind": "section",
                        "score": 80.0,
                        "path": sec["path"],
                        "doc_title": sec["doc_title"],
                        "heading": sec["heading"],
                        "start_line": sec["start_line"],
                        "end_line": sec["end_line"],
                        "episodes": sec.get("episodes", []),
                        "snippet": sec["summary"],
                    }
                )

    results.sort(key=lambda item: item["score"], reverse=True)
    return results[:limit]


def format_text(query: str, results: list[dict]) -> str:
    """Format search results in compact human/AI-readable text."""
    if not results:
        return f"No matches found for: {query!r}"
    lines = [f"Query: {query} ({len(results)} hits)"]
    for idx, hit in enumerate(results, 1):
        loc = f"{hit['path']}#L{hit['start_line']}-L{hit['end_line']}"
        eps = ", ".join(hit["episodes"][:6])
        ep_tag = f" [{eps}]" if eps else ""
        lines.append(f"{idx}. [{hit['score']}] {loc} :: {hit['heading']}{ep_tag}")
        if hit["snippet"]:
            lines.append(f"   {hit['snippet']}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Search US stock investing knowledge base.")
    parser.add_argument("query", nargs="?", default="", help="Search query")
    parser.add_argument("--limit", type=int, default=8, help="Max results to return")
    parser.add_argument(
        "--mode",
        choices=("all", "sections", "episodes", "episode-lookup"),
        default="all",
        help="Search scope",
    )
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    results = search_kb(args.query, limit=args.limit, mode=args.mode)
    if args.json:
        print(json.dumps({"query": args.query, "results": results}, ensure_ascii=False, indent=2))
    else:
        print(format_text(args.query, results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
