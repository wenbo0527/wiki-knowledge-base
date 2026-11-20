# L-76 · 定时任务的推送物必须是「情报」不是「流水账」（2026-11-20）

> 触发场景：文博反馈"好像没有看到 github 相关的需要我关注的信息？"
> 根因：不是没跑、不是没推送 —— **推的是 65 行扫描流水，被当成了情报**。
> 价值：一条通用的定时任务设计铁律 + 一个被忽略的自检维度（stdout 是不是给人看的）。

---

## 一、现象

文博明确说"看不到需要我关注的信息"。逐层排查结论是**每一环都正常**：

| 检查项 | 结果 |
|:---|:---|
| `github.track` cron 存在？ | ✅ 存在，`30 1 * * *` Asia/Shanghai，agent nick_fury |
| 每天跑了吗？ | ✅ 连续 11-12 → 11-20 每日 01:30，receipts 全 `ok` |
| 有报错吗？ | ✅ `consecutiveErrors: 0`，报告 0 个 ❌ |
| 推送成功了吗？ | ✅ `lastDelivered: true` / `lastDeliveryStatus: "delivered"` |
| 推送内容对吗？ | ❌ **推的是 `📦 bojieli/ai-agent-book... ✅ 58822⭐` 这种流水账** |

`lastDiagnosticSummary` 里存的就是当天被 announce 出去的 stdout 原文 —— 一眼看出问题：
**65 行 "repo → stars" 扫描流水**，没有任何"所以呢"。

用户看到的是每天早上 65 条星标数字，**一条 actionable 都没有**。

---

## 二、根因

`github_tracker.py` 的 `main()` 把**过程输出**（扫描流水）直接 print 到 stdout，
而 cron 的 `delivery.mode = announce` 推送的就是 **stdout**。

于是：
```
扫描流水（过程）→ stdout → announce → 飞书
```
**中间缺了一层"把过程翻译成结论"的动作。**

同时两个本该有的信号根本没进推送：
1. **增长扫描**（`github_growth_scanner.py`）—— 代码写好了，但 cron 从没被建成（见下）
2. **依赖台账**（`github_dep_ledger.py`）—— 同上，代码写好但从未被调度

---

## 三、治本：把 stdout 改成「可执行摘要」

改造 `github_tracker.py`（**它每天 01:30 已经在跑，改完自动生效，不需要新建 cron**）：

| 原 stdout | 新 stdout |
|:---|:---|
| 65 行 `📦 repo... ✅ N⭐` | `🔔 GitHub 关注摘要` + 三类信号 |
| 无信号判断 | 🆕 新增高增长（增速/天 + 简介）<br>🟡 改名（REST 真名 ≠ 请求名）<br>🔴 失效（404）<br>🚀 已订阅库 stars 增量 Top<br>📚 知识库引用问题（改名 + 死链 + 所在文件）|
| 扫描流水混在 stdout | **流水 → stderr**，stdout 只留摘要 |

实现要点：
- `build_actionable_digest(scan_results, prev_snap, growth, ledger)` 组装摘要
- 改名检测**不需要额外 API**：`GET /repos/{owner}/{repo}` 返回的 `full_name` 就是改名后的真名
  （实测 `Significant-Gravitas/Auto-GPT` → `Significant-Gravitas/AutoGPT`）
- 增长检测靠**本地 stars 快照**（`data/github_tracked_stars.json`）做差分，首次运行无基线则只报绝对增速
- 摘要同时落盘 `latest_digest.md`（可回溯 / 二次消费）

---

## 四、连带发现：两个"写好但没调度"的脚本

本次排查发现，系统里有 **2 个能力完备但从未被调度的脚本**：

| 脚本 | 能力 | 为何没跑 |
|:---|:---|:---|
| `scripts/github_growth_scanner.py` | 增长扫描 + 自动订阅 | **cron 没建成** —— `openclaw cron add` 因网关 CLI 认证握手失败一直报 `gateway connect failed` |
| `scripts/github_dep_ledger.py` | 依赖台账 + 死链/改名检测 | 同上 |

**教训**：能力建成 ≠ 能力在跑。**必须有"调度存在性"的自检**。
本次是用户在业务侧感知到的（"没看到信息"），不是靠监控发现的 —— 说明**监控只盯执行结果，没盯"该有的产出有没有出现"**。

> ⚠️ 网关 CLI 侧问题（`gateway closed (1000)`，WS 握手 101 成功但 CLI 身份握手被拒，
> `~/.openclaw/identity/` 为空目录）**3 天未自愈**，阻塞了所有"新增 cron"类操作。
> 治本方向：CLI 需要持久化 Ed25519 设备身份并用 challenge 的 ts 签名（见 docs/gateway/clients.md）。

---

## 五、治本清单（可复用）

| # | 规则 |
|:---:|:---|
| L-76.1 | **定时任务的 stdout 是"给人看的情报"，不是"给机器看的过程"**。过程 → stderr，结论 → stdout |
| L-76.2 | **announce 模式推的就是 stdout**。写 cron 前先想清楚"用户看到的第一行是什么" |
| L-76.3 | **推送内容必须回答"所以呢"**。纯数值快照（repo→stars）不是情报；信号（新增/改名/失效/增长）才是 |
| L-76.4 | **自建订阅层必须有总量上限**。增长扫描每天自动订阅 → 会无限膨胀（本次 3 天涨到 125 个）。设 `MAX_GROWTH_TOTAL`，超限按增速淘汰最低的 |
| L-76.5 | **能力建成 ≠ 能力在跑**。每个自建能力都要有"调度存在性"自检；光盯执行状态会漏掉"压根没被调度" |
| L-76.6 | **`str.replace` 改代码必须带 `assert`**。本次一个静默未命中的 replace 导致 GraphQL 从没请求 `watchers` 字段 → subs 恒为 0 → 刷星过滤形同虚设（改前静默无感，改后才暴露）|
| L-76.7 | **测试脚本里的 token/凭据别写死成占位符**。本次多次把 `***` 当真值发出去，产出 401/404 假象，浪费排查时间 |

---

## 六、边界守住

- ✅ 全程只读（GitHub API GET + 本地扫描），未改任何外部数据
- ✅ 未删除任何仓库、未改订阅白名单的既有条目（只增不减，上限淘汰也只动 growth 层自建部分）
- ✅ 摘要归档到 `latest_digest.md`，完整明细仍写 Wiki（`github_tracking_*.md`）与输出目录
- ✅ 未新建 cron（网关 CLI 不可用）—— 改用**改造既有 cron 的脚本**达成同等效果，且零调度风险

---

## 七、关联产物

| 产物 | 路径 |
|:---|:---|
| 改造后 tracker | `scripts/github_tracker.py` + `skills/rss-intelligence/scripts/github_tracker.py`（两份一致，cron argv 指后者）|
| 增长扫描器 | `scripts/github_growth_scanner.py`（新增 `--emit-summary-json` + `MAX_GROWTH_TOTAL` 上限）|
| 依赖台账 | `scripts/github_dep_ledger.py`（已被摘要调用）|
| stars 基线 | `data/github_tracked_stars.json` |
| 摘要归档 | `05_AgentOutput/agent_work/Nick/github/latest_digest.md` |

---

🕵️ nick_fury · 2026-11-20 09:35 CST · L-76 族 7 子条
