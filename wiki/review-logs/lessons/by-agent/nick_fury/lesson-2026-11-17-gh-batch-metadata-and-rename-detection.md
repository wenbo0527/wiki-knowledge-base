# L-71 · 批量抓 GitHub 元数据时，rc=1 不等于批次失败（2026-11-17）

> 触发场景：文博要求"整理知识库里看过哪些 GitHub 仓库"。
> 结果：874 个仓库盘点完成。过程中踩了两个**会静默丢数据**的坑，均已定位到根因并固化方法。

---

## 一、现象

批量用 GraphQL 拉 302 个仓库元数据（别名批量查询，25/批），**每一批都返回空**，但单条查询完全正常。

```
batch 8 FAILED / batch 9 FAILED / ... / DONE 0/302
```

---

## 二、根因 1：rc=1 ≠ 批次失败（**静默丢数据**，最危险）

GitHub GraphQL 在**批量查询中只要有一个 repo 解析不了**（已删除/私有/改名），整个响应的
`returncode` 就是 **1**，但 `data` 字段里**其余 repo 的数据是完整的**。

我的判错代码：

```python
if p.returncode == 0 and p.stdout.strip():   # ❌ rc=1 直接丢弃整批
    out = json.loads(p.stdout)
```

后果：**25 个有效仓库的数据被 1 个坏 repo 连坐丢弃**，且 stdout 里明明有数据。
调试到根因的判别式：

| 场景 | rc | stdout 有 data | 结论 |
|:---|:---:|:---:|:---|
| 全部存在 | 0 | ✅ | 正常 |
| **部分不存在** | **1** | **✅** | **数据可用，只看 stdout，忽略 rc** |
| 全部不存在 | 1 | ❌ | 真失败 |

**治本**：判成败看 `stdout` 能否解析出 `data`，**不看 rc**；坏 repo 单独记为 missing。

```python
out = json.loads(p.stdout)          # 不用 rc 过滤
data = out.get("data") or {}
for j, repo in enumerate(chunk):
    v = data.get(f"r{j}")
    if not v: missing.append(repo)  # 坏 repo 单独记账
```

---

## 三、根因 2：改名检测的三个不可靠手段（**会造假数据**）

要判定"引用名 A → 现名 B"，我依次试了三种方法，**前两种都会给出错误答案**：

| # | 方法 | 可靠性 | 失败案例 |
|:---:|:---|:---|:---|
| 1 | `gh api repos/{owner}/{repo}` 跟随重定向 | ❌ **不可靠** | `apache/incubator-datafusion` → 404（真实现名 `apache/datafusion`）；`bytedance/DeerFlow` → 404（真实 `bytedance/deer-flow`）；`salesforce/webarena` → 404（真实 `web-arena-x/webarena`）|
| 2 | Search API「同名高分匹配」 | ❌ **会造假** | `wenbo0527/personal-site` 被匹配到 `mldangelo/personal-site`（别人同名库）；`wenbo0527/fintech-data-platform` 被匹配到 `Sofiaanjum/Fintech-data-platform`（**别人的 fork**）|
| 3 | **fork 的 parent/source 链** | ✅ **权威** | 判别式：候选仓库的 `parent.full_name` / `source.full_name` **等于原引用名** → 该候选就是原仓库改名后的继任者 |

**关键**：方法 2 找到的"同名仓库"里，`fork=false` 且 `parent=None` → 说明它**根本不是**原仓库，
只是恰好同名（多为 0 star 的占坑库或他人 fork）。**必须用方法 3 复核，否则盘点报告会出现假的改名映射。**

**最终裁定流程（三步，全过才算改名）**：
1. Search API 找同名候选 → 得到候选列表
2. 候选逐个查 `parent`/`source` → 命中「parent == 原引用名」才算权威改名
3. 权威改名目标再做一次 **HTTP 200** 验证 → 才写入报告

12 条确认改名的判定结果（例）：
`Kimani54/superpowers` → `obra/superpowers`（318k⭐）· `bytedance/DeerFlow` → `bytedance/deer-flow`（85k⭐）·
`karpathy/microgpt` → `karpathy/nanochat`（60k⭐）· `zeit/docs` → `github/docs`（21k⭐）·
`apache/incubator-datafusion` → `apache/datafusion` · `salesforce/webarena` → `web-arena-x/webarena`。

---

## 四、根因 3：扫描噪声必须分类剔除，不能一锅端

`grep -oIE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+'` 会捞进三类**非仓库引用**：

| 噪声类型 | 例子 | 数量 |
|:---|:---|---:|
| URL 路径片段 | `owner/repo`、`sponsors/simonw`、`topics/css-architecture`、`en/get-started` | 23 |
| commit SHA 片段 | `simonw/36f567d1b3f8bb4ab4d872d477fbb295` | 17 |
| `.git` 后缀 | `bytedance/deer-flow.git` | 归一化后可解析 |

**治本**：正则只抓 `[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+` 会误吃 URL 路径；必须叠加
「owner 不在 URL 路径词表」+「name 不是纯 hex」两条过滤，并把剔除项**单独列表**而不是静默丢弃。

---

## 五、治本清单（可复用）

| # | 规则 |
|:---:|:---|
| L-71.1 | **GraphQL 批量查询判成败看 stdout 的 `data`，不看 rc**；rc=1 通常是"个别 repo 不存在"，不是批次失败 |
| L-71.2 | **坏 repo 逐个记账**，绝不连坐丢弃整批有效数据 |
| L-71.3 | **改名判定必须用 fork 的 parent/source 链**，Search API 同名匹配只能当候选、不能当结论 |
| L-71.4 | **改名结论必须 HTTP 200 复核**，三步全过才写进报告 |
| L-71.5 | **扫描噪声分三类剔除**（URL 路径 / SHA 片段 / `.git` 后缀），剔除项单独列表留痕，不静默丢弃 |
| L-71.6 | **口径先定义再统计**：987 原始引用 → 剔除 40 噪声 → 68 无法解析（12 改名 + 16 失效 + 40 噪声）→ **874 canonical** |

---

## 六、边界守住

- ✅ 全程**只读**：仅 `grep` + GitHub API GET，未对 Wiki / AgentOutput / Workspace 做任何写入或改写
- ✅ 唯一的写入是**新增**盘点报告与 CSV（未覆盖任何既有文件）
- ✅ 认证信息（`gh` token）仅用于 header，未落盘、未输出到报告
- ✅ 探查用不存在的 repo 名（`zzzzzzzz` 类）+ 单条 GET，不打真实数据

---

## 七、关联产物

| 产物 | 路径 |
|:---|:---|
| 盘点报告 | `Wiki/wiki/sources/github/GITHUB_REPOS_INVENTORY_20261117.md` |
| 机读 CSV | `Wiki/wiki/sources/github/github_repos_inventory_20261117.csv` |
| 关联 INC | 无（无事故，仅方法论教训）|

---

🕵️ nick_fury · 2026-11-17 CST · L-71 族 6 子条
<!-- project: path:/Users/wenbo/.openclaw/workspace -->
