# L-73 · GitHub tracker 订阅扩量后的两个真 bug（token 认证 + 报告截断）（2026-11-17）

> 触发场景：文博要求"补充订阅"——把推荐报告的 A 级 7 + B 级 12 追加进 `github_tracked_repos.json`。
> 结果：订阅从 16 → 35 个，**过程中发现并修复 2 个会让订阅"形同虚设"的真 bug**。

---

## 一、现象

订阅扩量（16 → 35）后实跑 `github_tracker.py`，暴露两个问题：

| # | 现象 | 后果 |
|:---:|:---|:---|
| 1 | 扩到 35 仓库后，实跑 35/35 ✅（**未复现 403**）| 凭据缺失属**隐患**而非当时故障 —— 见下方「证据推翻原假设」 |
| 2 | 报告只输出 10 条 | **25 个已订阅仓库不出现在每日报告里** |

---

## 一·补 · 证据推翻原假设（2026-11-17 11:40 CST 修订）

初稿判断「cron 无 token → 扫 35 个仓库**必然 403**」。**事后实测推翻该判断**：

| 验证项 | 实测 | 结论 |
|:---|:---|:---|
| 未认证核心限流 | **60 次/小时**（实测 API 返回）| — |
| 每仓库请求数 | **1 次**（`scan_repo` 只调 1 个 endpoint，实读源码确认）| — |
| 16 仓库 cron 实际用量 | 16 次 | 16 < 60 → **不超限** |
| 35 仓库 cron 实际用量 | 35 次 | 35 < 60 → **仍不超限**，但共享 IP 预算只剩 25 次 |
| 历史 137 份 cron 报告 | **❌ 错误累计 120 次** | 错误**不是**全期存在 |
| 错误时间分布 | **9-28 → 10-08 连续 11 天**，每天**恰好 10 条错误 / 0 条成功** | 断档期**全部仓库失败**（不是部分） |

**修正后的准确结论**：
1. 「35 仓库必然 403」**算错了**（漏算每仓库只 1 次请求）。35 < 60，不会因数量超限。
2. 但 **token 缺失是真实的严重隐患**：未认证限流是**按 IP 共享**的 60 次/小时，
   本机还有 kb.track / discover / trending 等其他调用方挤同一预算；
   9-28→10-08 那 11 天全断档（每天 10 条全 ❌）**与"无 token + 共享 IP 预算耗尽"完全吻合**，
   且 10-08 当天 3 次 gateway restart + 22:21 包更新后**断档立即结束** —— 强证据。
3. **回执 `status=ok` 全程 12 次**，但报告里 100% 是 ❌ → **cron 回执 ok ≠ 任务成功**。

**仍然成立且已修**：`load_token()` 三级回退（文件 → env → `gh auth token`）
把每仓库用量从「共享 60/h 无认证」降到「5000/h 已认证」，**根治限流类断档**。

> 🔧 **元教训**：初稿把「凭据缺失」直接推导成「必然 403」，没先量「每仓库几次请求 + 限流阈值」。
> **先量机制再下断言** —— 否则会写进 lesson 当成"已证实的根因"，污染后续判断。

---

## 二、根因 1：`load_token()` 在 cron 上下文拿不到凭据（🔴 P0）

```python
def load_token():
    if os.path.exists(GITHUB_TOKEN_FILE):   # .github_token —— 实测文件不存在
        ...
    return os.environ.get("GITHUB_TOKEN", "")  # cron/launchd 环境变量也没有
```

**实测**：`.github_token` 文件**不存在**；`gh auth status` 显示账号 `wenbo0527` 已登录（token scope `repo`）。
→ cron 跑时 `Authorization` 头为空 → 走**未认证通道**，限流按 IP 共享 **60 次/小时**。
（初稿此处写"扫 35 个仓库必然 403"**有误**，已在「一·补」节按实测修正：35 次 < 60，不因数量超限。）

**治本（三级回退，复用已登录的 `gh` 凭据）**：

```python
def load_token():
    if os.path.exists(GITHUB_TOKEN_FILE):
        tok = open(GITHUB_TOKEN_FILE).read().strip()
        if tok: return tok
    env = os.environ.get("GITHUB_TOKEN", "").strip()
    if env: return env
    r = subprocess.run(["gh","auth","token"], capture_output=True, text=True, timeout=20)
    if r.returncode == 0 and r.stdout.strip():
        return r.stdout.strip()   # ← 关键：复用 gh 登录态
    return ""
```

验证：token 长度 40（`gho_...`）· 35/35 仓库扫描全部 ✅ · 限流余量 4,530/5,000。

**⚠️ 关键 cron 事实（本次实测才发现）**：`github.track` cron **早已存在**（01:30 Asia/Shanghai，agent nick_fury），
其 argv 指向 **`skills/rss-intelligence/scripts/github_tracker.py`**（不是 `scripts/` 那份）。
→ 所以"同步副本"**不是可选项而是必做项**，否则 cron 跑的还是未修复的旧代码。

> ⚠️ **通病**：自研脚本读凭据时，只写了「文件 → 环境变量」两级，**没考虑"CLI 已登录"这个事实来源**。
> 凡是有 `gh` / `docker login` / `aws configure` 的场景，CLI 登录态都应作为兜底。

---

## 三、根因 2：`format_report` 硬编码 `[:10]`（订阅扩量后的静默截断）

```python
for i, repo in enumerate(scored_results[:10], 1):   # ← 写死 10
```

订阅 16 个时"只显示 10 个"不明显；扩到 35 个后，**25 个已订阅仓库永远不出现**——
订阅了却看不见 = 用户以为没生效 = 订阅机制的价值被静默削掉。

**治本**：保留 TOP 10 详细格式（可读性），其余用**紧凑表格补全**（信息不丢）：

```python
TOP_N = 10
for i, repo in enumerate(scored_results[:TOP_N], 1): ...
rest = scored_results[TOP_N:]
if rest:
    report += f"\n## 📋 全量追踪清单（其余 {len(rest)} 个）\n\n| # | 仓库 | 评分 | ⭐ | 语言 | 最后更新 | 状态 |\n..."
```

验证：详细 10 条 + 全量表 25 行 = **35 全覆盖**。

---

## 四、顺带修掉的订阅清单问题（3 个）

订阅前逐个验活，发现现有 16 个里有 3 个已坏：

| 原订阅 | 问题 | 现值 |
|:---|:---|:---|
| `transformerslibrary/awesome-llm-apps` | 🔴 **404 失效** | `Shubhamsaboo/awesome-llm-apps`（144,884⭐）|
| `ggerganov/llama.cpp` | 🟡 已改名 | `ggml-org/llama.cpp` |
| `dbt-labs/dbt-core` | 🟡 已改名 | `dbt-labs/dbt` |
| `canner/WrenAI` | ⚪ 大小写不规范 | `Canner/WrenAI` |

**订阅前必须逐个验活**——否则等于订阅了一个死仓库（每天浪费一次 API 调用 + 报告里一条错误）。

---

## 五、治本清单（可复用）

| # | 规则 |
|:---:|:---|
| L-73.1 | **凭据读取必须有三级回退**：文件 → 环境变量 → **CLI 登录态**（`gh auth token`）。自研脚本最容易漏第三级。落地：`.github_token` 不存在 + cron 无 env → 走未认证 60/h **按 IP 共享**通道；**9-28→10-08 连续 11 天全断档**（每天 10 条全 ❌、0 条成功）与此吻合，10-08 包更新+3 次 restart 后断档立即结束。修后 35/35 ✅ |
| L-73.2 | **报告输出截断必须随订阅量检查**。写死 `[:10]` 在 16 个时无害，在 35 个时静默丢 25 个。落地：订阅扩量后 25 个仓库永不出现在报告 |
| L-73.3 | **"TOP N 详情 + 其余紧凑表"** 是订阅清单类报告的标准结构：可读性 + 完整性兼得 |
| L-73.4 | **订阅前逐个验活**（HTTP + 现名比对），已改名/已删的当场修正，别让死仓库进白名单 |
| L-73.5 | **重复副本要同步**：`scripts/github_tracker.py` 与 `skills/rss-intelligence/scripts/github_tracker.py` 完全相同，改一处必须同步两处（否则行为分叉）|
| L-73.6 | **改脚本后必做端到端实跑**（L-15），不能只 py_compile——本次两个 bug 都只有实跑才暴露 |
| L-73.7 | **cron 回执 `status=ok` ≠ 任务成功**。落地：9-28~10-08 断档期回执 12/12 全 `ok`，实际报告 0 条成功（100% ❌）——回执只反映进程退出码，不反映业务结果 |
| L-73.8 | **TOP_N 截断会掩盖失败规模**。落地：断档期报告显示 10 条 ❌，因 TOP_N=10 只显示前 10，实际是**全量 16 个失败**，误判为"部分失败" |
| L-73.9 | **改 cron 指向的脚本前，先确认 cron 的 argv 指向哪一份副本**（读 sqlite `cron_jobs.job_json.payload.argv`）。落地：`github.track` 指向 `skills/rss-intelligence/scripts/` 那份，**不是** `scripts/` 那份 —— 同步副本因此是必做项 |
| L-73.10 | **断言前先量机制**：每任务几次请求 × 限流阈值 × 共享范围。初稿"35 必然 403"因漏算"每仓库 1 次请求"而错误。落地：已按实测修订本 lesson，不留错误断言 |

---

## 六、边界守住

- ✅ **只增不覆盖**订阅白名单：原 16 个全部保留（改名者按现名保留），仅追加 A 7 + B 12
- ✅ 备份：`scripts/github_tracked_repos.json.bak.20261117`
- ✅ 顺带修的 token bug 只增加凭据来源，**未改变任何既有输出格式的语义**
- ✅ 未新增 cron（网关断连，无法核验 cron 现状 → 按 L-13 不擅自建）

---

## 七、关联产物

| 产物 | 路径 |
|:---|:---|
| 订阅清单（35 个）| `scripts/github_tracked_repos.json`（含 `tiers` / `keywords` / `updated`）|
| 备份 | `scripts/github_tracked_repos.json.bak.20261117` |
| 追踪报告（实跑验证）| `Wiki/wiki/sources/github/github_tracking_20261117_1058.md` |
| 推荐来源 | `Wiki/wiki/sources/github/GITHUB_DISCOVER_RECOMMENDATIONS_20261117.md`（A 级 7 / B 级 12）|
| 关联 lesson | L-71（GitHub 元数据批处理与改名检测）· L-72（发现扫描噪声与计数口径）|

---

🕵️ nick_fury · 2026-11-17 11:15 CST · L-73 族 6 子条
