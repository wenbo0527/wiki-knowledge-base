#!/usr/bin/env python3
"""
wiki_index_builder.py — Wiki 倒排索引 + BM25 构建器

🎯 目的 1（产品定义）：
  为 Wiki 全文检索提供索引层，把 O(N) 全库 grep 降为 O(1) 字典查表。
  - 输入：Wiki 全库 .md（3,550 篇 · 2026-10-20 实测）
  - 输出：data/wiki_index.json（倒排表 + 文档元数据 + BM25 统计量）
  - 时间：手动/Cron 每日重建（全量 < 60s）

🔀 10-20 改造背景（INC-2026-10-20-001）:
  - 原 wiki_search.py WIKI_ROOT 指向已废弃路径
    /Users/wenbo/Documents/05_AgentOutput/agent_work/Nick/Nick_Wiki/wiki
  - 导致搜索"永远 0 结果 + exit 0"（静默失败 · L-66 路径错位同源）
  - 真实路径：/Users/wenbo/Documents/project/Wiki/wiki

⚠️ L-17 铁律：写前已 read 3 行 frontmatter（title/author/product_domain/doc_type/tags/date）
⚠️ 零外部依赖：jieba 未装 → 纯 Python bigram 中文分词 + rank_bm25（已装）
"""

import json
import re
import sys
import time
from pathlib import Path

# === 配置 ===
WIKI_ROOT = Path("/Users/wenbo/Documents/project/Wiki/wiki")  # 10-20 修正（L-66）
INDEX_PATH = Path("/Users/wenbo/Documents/project/Wiki/sources/wiki_index.json")

# 中文停用词（bigram 分词后高频噪声）
CN_STOP = {
    "的", "了", "和", "是", "在", "有", "与", "及", "或", "等", "这", "那", "个",
    "我", "你", "他", "她", "它", "们", "为", "以", "对", "从", "到", "被", "把",
    "就", "都", "而", "及", "其", "之", "也", "很", "并", "但", "不", "上", "下",
}
EN_STOP = {
    "the", "a", "an", "of", "to", "and", "in", "for", "on", "with", "at", "by",
    "is", "are", "was", "were", "be", "been", "being", "have", "has", "had",
}


def tokenize(text: str) -> list:
    """中文 bigram + 英文单词 混合分词（零依赖）
    - 英文/数字：按非字母数字切分
    - 中文：连续中文段切 bigram（2 字滑窗），单字段落保留
    """
    tokens = []
    # 英文 + 数字
    for w in re.findall(r"[a-zA-Z][a-zA-Z0-9_]{1,}", text):
        wl = w.lower()
        if wl not in EN_STOP and len(wl) >= 2:
            tokens.append(wl)
    # 数字（百分比等）
    for n in re.findall(r"\d+(?:\.\d+)?%?", text):
        tokens.append(n)
    # 中文 bigram
    for seg in re.findall(r"[\u4e00-\u9fff]+", text):
        if len(seg) == 1:
            if seg not in CN_STOP:
                tokens.append(seg)
            continue
        for i in range(len(seg) - 1):
            bg = seg[i:i + 2]
            if bg not in CN_STOP:
                tokens.append(bg)
    return tokens


def parse_frontmatter(content: str) -> dict:
    """解析 YAML frontmatter（轻量版，只取 key: value 和 tags: [a, b]）"""
    meta = {}
    if not content.startswith("---"):
        return meta
    end = content.find("\n---", 3)
    if end == -1:
        return meta
    block = content[3:end]
    for line in block.split("\n"):
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        k = k.strip()
        v = v.strip().strip("'\"")
        if k == "tags":
            inner = v.strip("[]")
            meta["tags"] = [t.strip().strip("'\"") for t in inner.split(",") if t.strip()]
        else:
            meta[k] = v
    return meta


def build_index(limit: int = None, verbose: bool = True):
    """构建倒排索引 + BM25 统计量"""
    t0 = time.time()
    files = sorted(WIKI_ROOT.rglob("*.md"))
    if limit:
        files = files[:limit]

    inverted = {}      # token -> {doc_id: tf}
    docs = {}          # doc_id -> {path, title, date, tags, category, len}
    doc_len = {}       # doc_id -> token count

    for i, fp in enumerate(files, 1):
        try:
            content = fp.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue

        meta = parse_frontmatter(content)
        doc_id = str(i)
        rel = str(fp.relative_to(WIKI_ROOT))

        # 正文去掉 frontmatter，减少噪声
        body = content
        if content.startswith("---"):
            end = content.find("\n---", 3)
            if end != -1:
                body = content[end + 4:]

        # 标题权重加倍（title + 正文）
        title = meta.get("title", fp.stem)
        text = f"{title} {title} {body}"

        tokens = tokenize(text)
        if not tokens:
            continue

        tf = {}
        for t in tokens:
            tf[t] = tf.get(t, 0) + 1

        for t, c in tf.items():
            inverted.setdefault(t, {})[doc_id] = c

        doc_len[doc_id] = len(tokens)
        rel_parts = Path(rel).parts
        docs[doc_id] = {
            "path": str(fp),
            "rel": rel,
            "title": title,
            "date": meta.get("date", ""),
            "author": meta.get("author", ""),
            "domain": meta.get("product_domain", ""),
            "doc_type": meta.get("doc_type", ""),
            "tags": meta.get("tags", []),
            "category": rel_parts[0] if len(rel_parts) > 1 else "_root",
        }

        if verbose and i % 500 == 0:
            print(f"  [{i}/{len(files)}] {rel}")

    avg_len = sum(doc_len.values()) / max(1, len(doc_len))

    index = {
        "meta": {
            "built_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "wiki_root": str(WIKI_ROOT),
            "total_files": len(files),
            "indexed_docs": len(docs),
            "total_tokens": len(inverted),
            "avg_doc_len": round(avg_len, 2),
            "build_seconds": round(time.time() - t0, 2),
            "builder_version": "v1.0",
        },
        "docs": docs,
        "inverted": inverted,
        "doc_len": doc_len,
    }

    INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)
    INDEX_PATH.write_text(json.dumps(index, ensure_ascii=False), encoding="utf-8")

    if verbose:
        print()
        print("=" * 60)
        print(f"✅ 索引构建完成 · {time.time() - t0:.1f}s")
        print(f"   文件总数     : {len(files):,}")
        print(f"   索引文档数   : {len(docs):,}")
        print(f"   唯一 token   : {len(inverted):,}")
        print(f"   平均文档长度 : {avg_len:.1f}")
        print(f"   索引文件     : {INDEX_PATH}")
        size_mb = INDEX_PATH.stat().st_size / 1024 / 1024
        print(f"   索引大小     : {size_mb:.2f} MB")
    return index


if __name__ == "__main__":
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else None
    build_index(limit=limit)