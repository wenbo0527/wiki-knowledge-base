#!/usr/bin/env python3
"""
wiki_search.py — Wiki 全文检索（BM25 倒排索引版）

🎯 目的 1（产品定义）：
  Wiki 唯一搜索入口，取代"全库 grep"（O(N) → O(1) 查表 + BM25 排序）。
  - 输入：关键词（支持中文 bigram / 英文单词）
  - 输出：按 BM25 相关度排序的命中列表（含标题/摘要/路径/日期/标签）
  - 时间：毫秒级（索引 2,571 篇 · 266K token）

🔀 10-20 改造（INC-2026-10-20-001 · L-66 路径错位治本）:
  ❌ 旧版：WIKI_ROOT 指向已废弃路径
       /Users/wenbo/Documents/05_AgentOutput/agent_work/Nick/Nick_Wiki/wiki
     → 搜索恒返回「0 结果」且 exit 0（静默失败，会污染下游判断）
  ✅ 新版：路径修正 + 索引层 + 索引缺失时 exit 2（不静默）

用法:
  python3 wiki_search.py "ETF"                 # Top 10
  python3 wiki_search.py "AI Agent" -n 20       # Top 20
  python3 wiki_search.py "ETF" --category insights
  python3 wiki_search.py "ETF" --since 2026-09-01
  python3 wiki_search.py "ETF" --rebuild        # 重建索引后搜
  python3 wiki_search.py "ETF" --json           # 机器可读输出
"""

import argparse
import json
import math
import re
import subprocess
import sys
from pathlib import Path

# === 配置 ===
WIKI_ROOT = Path("/Users/wenbo/Documents/project/Wiki/wiki")  # 10-20 修正（L-66）
INDEX_PATH = Path("/Users/wenbo/Documents/project/Wiki/sources/wiki_index.json")
BUILDER = Path(__file__).parent / "wiki_index_builder.py"

# BM25 参数
K1 = 1.5
B = 0.75

CN_STOP = {
    "的", "了", "和", "是", "在", "有", "与", "及", "或", "等", "这", "那", "个",
    "我", "你", "他", "她", "它", "们", "为", "以", "对", "从", "到", "被", "把",
    "就", "都", "而", "其", "之", "也", "很", "并", "但", "不", "上", "下",
}
EN_STOP = {
    "the", "a", "an", "of", "to", "and", "in", "for", "on", "with", "at", "by",
    "is", "are", "was", "were", "be", "been", "being", "have", "has", "had",
}


def tokenize(text: str) -> list:
    """中文 bigram + 英文单词 + 数字（与 wiki_index_builder.py 保持一致）"""
    tokens = []
    for w in re.findall(r"[a-zA-Z][a-zA-Z0-9_]{1,}", text):
        wl = w.lower()
        if wl not in EN_STOP and len(wl) >= 2:
            tokens.append(wl)
    for n in re.findall(r"\d+(?:\.\d+)?%?", text):
        tokens.append(n)
    for seg in re.findall(r"[一-鿿]+", text):
        if len(seg) == 1:
            if seg not in CN_STOP:
                tokens.append(seg)
            continue
        for i in range(len(seg) - 1):
            bg = seg[i:i + 2]
            if bg not in CN_STOP:
                tokens.append(bg)
    return tokens


def load_index():
    """加载索引。缺失 → exit 2（L-15：0 结果不允许静默）"""
    if not INDEX_PATH.exists():
        print(f"🔴 索引不存在: {INDEX_PATH}", file=sys.stderr)
        print("   请先运行: python3 wiki_index_builder.py", file=sys.stderr)
        return None
    try:
        with open(INDEX_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"🔴 索引加载失败: {e}", file=sys.stderr)
        return None


def bm25_search(index, query, top_n=10, category=None, since=None):
    """BM25 检索"""
    docs = index["docs"]
    inverted = index["inverted"]
    doc_len = index["doc_len"]
    n_docs = max(1, index["meta"]["indexed_docs"])
    avg_len = index["meta"]["avg_doc_len"] or 1.0

    q_tokens = tokenize(query)
    if not q_tokens:
        return []

    scores = {}
    for t in set(q_tokens):
        postings = inverted.get(t)
        if not postings:
            continue
        # BM25 IDF（含 Robertson 变体，负值截断为 0.01 防止常见词反向惩罚）
        df = len(postings)
        idf = math.log(1 + (n_docs - df + 0.5) / (df + 0.5))
        if idf <= 0:
            idf = 0.01
        for doc_id, tf in postings.items():
            dl = doc_len.get(doc_id, avg_len)
            denom = tf + K1 * (1 - B + B * dl / avg_len)
            scores[doc_id] = scores.get(doc_id, 0.0) + idf * (tf * (K1 + 1)) / denom

    results = []
    for doc_id, score in scores.items():
        meta = docs.get(doc_id)
        if not meta:
            continue
        if category and meta.get("category") != category:
            continue
        if since and meta.get("date", "") < since:
            continue
        results.append((score, doc_id, meta))

    results.sort(key=lambda x: x[0], reverse=True)
    return results[:top_n]


def make_snippet(path, query, width=120):
    """从原文提取命中片段"""
    try:
        content = Path(path).read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return ""
    q_lower = query.lower()
    for kw in [query] + query.split():
        idx = content.lower().find(kw.lower())
        if idx != -1:
            start = max(0, idx - width // 2)
            snippet = content[start:start + width].replace("\n", " ").strip()
            return f"...{snippet}..."
    return ""


def rebuild():
    """调用索引构建器"""
    print("🔄 重建索引中...", file=sys.stderr)
    r = subprocess.run([sys.executable, str(BUILDER)], capture_output=True, text=True)
    sys.stderr.write(r.stderr)
    return r.returncode == 0


def main():
    p = argparse.ArgumentParser(description="Wiki 全文检索（BM25）")
    p.add_argument("query", help="搜索关键词")
    p.add_argument("-n", "--top", type=int, default=10, help="返回条数（默认 10）")
    p.add_argument("--category", help="按分类过滤（insights/topics/methodologies/...）")
    p.add_argument("--since", help="仅 date >= YYYY-MM-DD")
    p.add_argument("--json", action="store_true", help="JSON 输出")
    p.add_argument("--rebuild", action="store_true", help="先重建索引")
    p.add_argument("--snippet", action="store_true", help="附原文片段")
    args = p.parse_args()

    if args.rebuild and not rebuild():
        print("🔴 索引重建失败", file=sys.stderr)
        return 2

    index = load_index()
    if index is None:
        return 2

    results = bm25_search(index, args.query, args.top, args.category, args.since)

    if args.json:
        out = [
            {
                "score": round(s, 3),
                "title": m.get("title", ""),
                "path": m.get("path", ""),
                "rel": m.get("rel", ""),
                "date": m.get("date", ""),
                "tags": m.get("tags", []),
                "category": m.get("category", ""),
            }
            for s, _, m in results
        ]
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0 if results else 1

    meta_info = index["meta"]
    print(f"\n🔍 Wiki 搜索: '{args.query}'")
    print(f"   索引: {meta_info['indexed_docs']:,} 篇 · "
          f"{meta_info['total_tokens']:,} token · 构建于 {meta_info['built_at']}")
    if args.category:
        print(f"   过滤: category={args.category}")
    if args.since:
        print(f"   过滤: date>={args.since}")
    print("=" * 68)

    if not results:
        print(f"\n未找到匹配 '{args.query}' 的页面")
        print("💡 提示：可试 --rebuild 重建索引，或换更短的关键词")
        return 1

    for i, (score, doc_id, m) in enumerate(results, 1):
        tags = f" [{'/'.join(m.get('tags', []))}]" if m.get("tags") else ""
        print(f"\n{i}. {m.get('title', '(无标题)')}{tags}")
        print(f"   📊 score={score:.2f} | 📅 {m.get('date', 'n/a')} | "
              f"📂 {m.get('category', '')}/{Path(m.get('rel', '')).name}")
        print(f"   🔗 {m.get('path', '')}")
        if args.snippet:
            sn = make_snippet(m.get("path", ""), args.query)
            if sn:
                print(f"   💬 {sn}")

    print(f"\n{'=' * 68}")
    print(f"✅ 命中 {len(results)} 条（Top {args.top}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())