---
title: INC-2026-10-20-001 Wiki 搜索脚本路径失效 + 静默失败
author: 尼克·弗瑞 🕵️
product_domain: PD-RESEARCH
doc_type: 其他
tags: [incident, wiki, search, silent-failure, L-66]
date: 2026-10-20
---

# INC-2026-10-20-001：Wiki 搜索脚本路径失效 + 静默失败

> **数据截止**：2026-10-20 14:46 CST
> **数据源**：`ls -d` / `py_compile` / 端到端运行 / `grep` 对照（L-37 治本 · 全部硬测量）
> **状态**：✅ 已修复（10-20 14:32-14:45）
> **教训族**：L-69（新增 6 子条）

---

## 一、现象

文博要求检查 Wiki 搜索能力，实测发现：

```bash
$ cd /Users/wenbo/Documents/project/Wiki/scripts
$ python3 wiki_search.py "Agent"
🔍 搜索 Wiki: 'Agent'
未找到匹配 'Agent' 的页面
$ echo $?
0        # ← 静默失败
```

同一时间，`grep` 对同一目录/关键词命中 1,501 个文件。**搜索工具与事实完全相反**。

---

## 二、根因

### 根因 1：路径错位（L-66 同源）

```python
# scripts/wiki_search.py 第 23 行（改造前）
WIKI_ROOT = Path("/Users/wenbo/Documents/05_AgentOutput/agent_work/Nick/Nick_Wiki/wiki")
```

```bash
$ ls -d /Users/wenbo/Documents/05_AgentOutput/agent_work/Nick/Nick_Wiki/wiki
ls: ...: No such file or directory        # ❌ 路径不存在

$ ls -d /Users/wenbo/Documents/project/Wiki/wiki   # ✅ 真实路径
```

该路径属 L1 一次性产物目录（`05_AgentOutput/agent_work/Nick/`），而 Wiki 知识库实际在
`/Users/wenbo/Documents/project/Wiki/wiki`。**搜索目标与真实知识库是两个不同位置。**

### 根因 2：静默失败（比报错更危险）

- 路径不存在 → `rglob('*.md')` 返回空迭代器 → 循环体不执行 → `results` 为空
- 空结果分支直接 `print("未找到匹配...")` 并 **return 0**

调用方无法从返回码区分「真的没有」与「根本没搜到」。
**任何依赖此脚本做"是否存在"判断的上游逻辑，都会被喂入假阴性。**

> ⚠️ 若 10-14 的 D1 评分模块当初复用此脚本，全部文章都会被判为「KB 未覆盖」→ 5 星虚高。
> 实际未复用（独立 grep 真实路径），故未造成实际污染。

---

## 三、影响面

| 项 | 评估 |
|:---|:---|
| 功能影响 | Wiki **唯一**的人工搜索入口失效，3,550 篇文档实际不可检索 |
| 数据污染 | 无（无人调用此脚本：Nick 工作区 0 调用方，属孤儿脚本） |
| 潜伏期 | 无法确定。备份文件时间戳 2026-04-08，最长可能潜伏 **6 个月+** |
| 严重度 | 🔴 高（能力缺失 + 静默失败，潜伏期长） |

---

## 四、修复

### 1. 路径修正（L-66 治本）

```python
WIKI_ROOT = Path("/Users/wenbo/Documents/project/Wiki/wiki")
```

### 2. 重建搜索能力（索引层）

新增 `scripts/wiki_index_builder.py`：

- 中文 bigram + 英文单词 + 数字，**零外部依赖**（jieba 未装，`rank_bm25` 已装）
- 构建倒排索引 `sources/wiki_index.json`

实测构建结果：

| 指标 | 值 |
|:---|:---|
| 索引文档数 | 2,571 篇 |
| 唯一 token | 266,514 |
| 构建耗时 | **1.8s** |
| 索引大小 | 22.82 MB |

### 3. 重写搜索脚本（BM25 + 禁静默）

`wiki_search.py` 重写要点：

- BM25 排序（k1=1.5, b=0.75，IDF 采用 `log(1 + (N-df+0.5)/(df+0.5))`）
- 标题 token 加权（title 重复一次）
- 支持 `--category` / `--since` / `--json` / `--snippet` / `--rebuild` 过滤
- **索引缺失 → exit 2**（不再静默）

### 4. 回归验证（L-15 端到端）

```
旧版："Agent" → 0 结果 / exit 0
新版："Agent" → 5 条命中 / exit 0，score 1.63~1.64，结果相关（Agent 工程/多 Agent/财经 Agent）
```

---

## 五、附带发现（重要口径修正）

| 口径 | 数值 | 说明 |
|:---|:---|:---|
| `Wiki/` 全目录 `.md` | 3,550 | 含 `sources/` `scripts/` `_deprecated/` |
| **`wiki/` 知识库本体** | **2,571** | 索引实际覆盖范围 |

10-20 13:46 汇报中曾用 3,550 作为 Wiki 规模口径，**不准确**，此处更正。

---

## 六、教训（L-69）

| # | 教训 | 落地 |
|:---:|:---|:---|
| L-69.1 | 脚本路径必须实测 `ls -d`，不能凭记忆写 | 改造第一步必查路径 |
| L-69.2 | **静默失败比报错更危险**：0 结果必须 raise，不能 return 0 | 索引缺失 → exit 2 |
| L-69.3 | 孤儿脚本（0 调用方）仍需定期验证，否则长期潜伏 | 本例潜伏 ≥6 个月 |
| L-69.6 | 报告规模口径必须区分「目录全量」vs「索引覆盖」 | 3,550 → 2,571 更正 |

---

## 七、关联

- **INC-2026-10-20-002**（同轮发现 · P0）：`kb_dedup.py` 的 `_wiki_search()` 漏 `-r`，
  导致 D1 评分自 10-14 起恒返回 0，评分数据 6 天全程失真
- **L-66**（路径错位族首）：本 INC 为其第二次实证

---

*🕵️ 尼克·弗瑞 · 2026-10-20 14:46 CST*