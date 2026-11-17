# L-72 · 发现扫描的三类噪声 + 引用频次必须区分"策展内容"与"自动生成"（2026-11-17）

> 触发场景：文博要求"搜索我们还没订阅、值得关注的 GitHub 库"（例：Agent 学习手册）。
> 结果：24 条主题检索 → 649 命中 → 剔除 1,110 已知/已订阅 + 约 256 噪声 → 人工复核推荐 26 个。
> 价值：修掉一个**会得出错误结论的计数口径**，并沉淀发现扫描的噪声分类。

---

## 一、现象

首轮扫描产出 621 候选，但人工浏览时大量是垃圾：

| 噪声类型 | 例子 | 判定特征 |
|:---|:---|:---|
| 政治内容库 | `cirosantilli/china-dictatorship`（3.3k⭐，命中 3 条 query）| desc 含政治宣传关键词 |
| **镜像 spam 家族** | `topapothecarycanal/ai--manus2.0` / `toppatronweave/ai--manus2.0` / `topconstableinlet67/ai--manus2.0` | desc 完全相同、owner 名随机前缀 |
| 领域无关高星 | `K-Dense-AI/scientific-agent-skills` 57k⭐ | 命中 query 但与用户主线弱相关 |

**镜像 spam 家族是最阴险的一类**：它们 desc 完全一致，只有 owner 不同，且 owner 名是**随机生成的**（`topapothecarycanal` / `toppatronweave` / `topconstableinlet67`）。逐个看发现不了，必须**按 desc 聚类**才暴露。

---

## 二、根因 1：引用频次口径 —— 「124 次」是假象

首份盘点报告的「高频引用 TOP 25」显示 `langchain-ai/langgraph` 出现 **124 次**，
我据此对文博说"这是你的依赖清单，散落在 100+ 个文件里，没有统一台账"。

**这是错的。** 复核后发现：

| 层 | langgraph 出现次数 | 真相 |
|:---|---:|:---|
| Wiki 全量 grep | 126 | 含 124 个**自动生成**的 `wiki/sources/github/github_tracking_*.md` 每日追踪报告 |
| **剔除自动生成文件后（策展内容）** | **2** | 真实的知识引用只有 2 处 |

Wiki 里有 **135 个** `github_tracking_*.md`（每天 01:30 cron 自动生成，内容是同一批 16 个白名单仓库）。
它们把"每天追踪同一批仓库"变成了"引用 124 次"的假象。

**策展内容层**（insights/topics/entities/concepts + 最佳实践 + AgentOutput 工作文档，剔除 RSS 原文归档与自动生成文件）：
**151 个 unique 仓库 / 253 次引用** —— 这才是真实的知识依赖密度。

### 三个必须区分的"引用"概念

| 概念 | 定义 | 本例数值 |
|:---|:---|---:|
| ① 全量 grep 命中 | 任何文件里的任何一次字符串出现 | 1,826（Wiki）|
| ② 自动生成层 | cron 每日重复产出的追踪报告 | 124 文件 × 同一批仓库 |
| ③ **策展内容层** | 人/agent 主动写入的知识文档 | **253 次 / 151 仓库** |

**做依赖密度分析必须用 ③**。用 ① 会得出"你的依赖极度集中且散落各处"的错误结论。

---

## 三、根因 2：Search API 的同名匹配会造假

延续 L-71.3 的坑，这次在**发现方向**上再次踩到：

`wenbo0527/personal-site`（文博自己的私有 monorepo，2026-07-21 决策记录里有）
用 Search API 匹配到 `mldangelo/personal-site`（**别人的同名库**，1.7k⭐）。

**权威判定**：`gh api "user/repos?per_page=100&affiliation=owner"` 能列出**用户自己的全部仓库（含私有）**。
跑一遍才发现 `personal-site` **根本不在列表里** —— 它已解散为
`wenbo0527/wenbo0527`(主页) + `writings`(博客) + `ai-diagnoser` + `ask-xiaoshu`。

**治本**：自有仓库的改名/解散判定，**必须**先跑 `user/repos?affiliation=owner` 拿全量（含私有），
不能用 Search API 猜。

---

## 四、治本清单（可复用）

| # | 规则 |
|:---:|:---|
| L-72.1 | **引用频次必须分三层报告**：全量 grep / 自动生成层 / 策展内容层。做依赖分析**只用策展层** |
| L-72.2 | **自动生成文件必须显式排除**再算密度：`github_tracking_*.md`、`github_discover_*.md`、RSS 原文归档 `sources/rss/articles/` |
| L-72.3 | **镜像 spam 家族按 desc 聚类识别**，不能逐个人工看；同 desc + owner 随机 = 家族，全家桶只留最高星 |
| L-72.4 | **政治/无关内容库要按 desc 关键词剔除**，高星不等于相关 |
| L-72.5 | **自有仓库判定用 `user/repos?affiliation=owner`**（含私有），Search API 同名匹配不可信 |
| L-72.6 | **发现扫描的推荐理由必须人工核验 README**，不能只靠 desc + stars；stars 排序 ≠ 用户价值排序 |
| L-72.7 | **推荐按"补结构性缺口"排序，不按 stars**。本次 A 级第一是 4.3k⭐ 的中文架构书，不是 57k⭐ 的垂直库 |

---

## 五、边界守住

- ✅ 全程**只读**：仅 GitHub API GET + 本地扫描，**未修改** `github_tracked_repos.json`、**未新增 cron**、未改动知识库既有文件
- ✅ 唯一写入是**新增**推荐报告与 CSV
- ✅ token 未落盘（用 `gh auth token` 运行时取）
- ✅ 候选逐个 HTTP 验活 + README 抽样核验后才进推荐

---

## 六、关联产物

| 产物 | 路径 |
|:---|:---|
| 推荐报告 | `Wiki/wiki/sources/github/GITHUB_DISCOVER_RECOMMENDATIONS_20261117.md` |
| 机读 CSV | `Wiki/wiki/sources/github/github_discover_recommendations_20261117.csv` |
| 盘点报告（同日，**频次口径需按 L-72.1 复核**）| `Wiki/wiki/sources/github/GITHUB_REPOS_INVENTORY_20261117.md` |
| 关联 lesson | L-71（同日 · GitHub 元数据批处理与改名检测）|

---

🕵️ nick_fury · 2026-11-17 11:05 CST · L-72 族 7 子条
