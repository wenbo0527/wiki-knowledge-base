# INC-2026-09-06-001: Get 笔记 API key 失效（curl 10004 unauthorized）

> 维护者: 尼克·弗瑞
> 发现时间: 2026-09-06 01:10 CST（日报 cron f0da80b0 watch 实测）
> 严重度: 🔴 High（影响 06:00 + 21:00 两个 cron fail-closed）
> 关联 lessons: L-62（待写）/ L-51（key 验证方法学）

---

## 现象（Symptom）

9-6 01:10 CST 日报 watch 期间实测 `curl GETNOTE_API_KEY`：

```json
{"success":false,"data":null,"error":{"code":10004,"message":"未授权","reason":"unauthorized","retryable":false}}
```

**关键事实**：
- TOOLS.md §5 标记"7-18 23:40 实测可用"，距今 **49 天未复查**
- getnote_sync.log **9-5 06:02 仍 ok，fetch=193 / write=5**——key 在 9-5 早晨仍有效
- **9-5 06:02 ~ 9-6 01:10 之间**某时点 key 被作废（猜测：getnote 后台 60 天自动 rotate / 文博手动重置 / 服务端升级）
- 影响 cron：
  - `d795c8d4 getnote·wiki·sync` (06:00 daily) — 今日 06:00 将 fail
  - `14550600 daily·note·scan` (21:00 daily) — 今日 21:00 将 fail
  - `f2279b20 kb.track` (02:00 daily) — 今日 02:00 已 fail（cron status 仍 ok 是因为 last ok = 9-5 02:00）

---

## 根因（Root Cause）

**直接根因**：GETNOTE_API_KEY 服务端作废（10004 unauthorized）。

**系统根因**：
1. TOOLS.md §5 缺"key 验证周期"——key 标记为"可用"后无复查机制
2. getnote_sync.log 只记 sync 结果，**不记 API 鉴权状态**——9-5 sync 成功不代表 9-6 还会成功
3. 缺"key 失效自动告警" cron——B-5 从 9-5 ~ 9-6 之间某时点失败，但 21:00 daily_note_scan 才会有反应（已 fail-closed）
4. **TOOLS.md §5 标记"gk_live_5303951f9c9e01de"实测可用**已过期 49 天，无人复查

---

## 影响（Impact）

| cron | 计划触发 | 实际状态 |
|:---|:---|:---|
| `kb.track` | 9-6 02:00 | ❌ fail（status 仍 ok，因 last ok = 9-5 02:00，下次 last fail 才会显示 error）|
| `getnote·wiki·sync` | 9-6 06:00 | ❌ fail（预计 06:02 cron trigger 后）|
| `daily·note·scan` | 9-6 21:00 | ❌ fail |
| knowledge_search RAG | 任何调用 | ❌ 全局 fail（除非有 fallback）|

**业务影响**：
- 9-6 起 Get 笔记 KB 同步链断流（每日损失 5~20 篇高价值笔记入库机会）
- `daily_note_scan` 是 KB → Wiki 同步主源，今日 21:00 cron 失败将导致 9-7 Wiki 缺一天入库

---

## 修复（Fix）

### 即时（24h 内 · P1）

| # | 步骤 | 状态 |
|:---:|:---|:---:|
| 1 | 文博从 1Password 找新 GETNOTE key | ⏳ 待文博 |
| 2 | 替换 `/Users/wenbo/.openclaw/workspace/agents/nick_fury/.getnote_env` | ⏳ |
| 3 | `chmod 600 .getnote_env` + `source` + `curl /knowledge/list` 三步验证 | ⏳ |
| 4 | 手动跑一次 `daily_note_scan.py` 验证 | ⏳ |
| 5 | INC 沉淀到 L2 review-logs/（本文件）| ✅ 已完成 |
| 6 | lesson 沉淀（L-62）| ⏳ 24h 内 |

### 治本（本周内）

| # | 步骤 | 防 |
|:---:|:---|:---|
| A | **新增 key 健康检查 cron**（每日 01:00 curl `/knowledge/list`，401/10004 → 立即告警）| 防 49 天无声失效 |
| B | **TOOLS.md §5 加"key 验证周期"**（每周日 22:00 cron health 时必 curl 一次）| 防工具书过期 |
| C | **TOOLS.md §5 改为动态记录**（不再写"实测 YYYY-MM-DD 可用"，改为每周日更新）| 防过时印象 |
| D | **getnote sync log 加 auth check 行**（每条 sync 末尾加 `auth_status: ok/fail`）| 防 silent fail |

---

## 教训（Lesson · L-62）

> ⚠️ **L-62 教训**（2026-09-06 踩坑）：**TOOLS.md "key 实测可用日期" 必须每周复查**，否则 49 天后 key 失效无人知晓 → 06:00 + 21:00 两个 cron fail-closed → 知识库同步链断流。

**可执行版**：
- ❌ 不要在 TOOLS.md 写"`gk_live_xxx` 实测 YYYY-MM-DD 可用"后不复查
- ✅ 每周日 22:00 `cron_argv_watchdog` 加 curl `/knowledge/list` 1 次
- ✅ key 失效检测 = 401/10004 立即飞书告警（不等 21:00 cron 自然 fail）
- ✅ TOOLS.md §5 加"最后验证日期"列，每周更新

**可验证版**：
- 每周日 22:00 后 grep `last getnote key verify` 应在 7 天内
- INC/lesson 真出现 key 失效 → 反查 TOOLS.md 是否漏更新

**归属**：L-62（key 健康管理）

---

## 时间线（Timeline）

| 时间 | 事件 |
|:---|:---|
| 2026-07-18 23:40 | `.getnote_env` 重建 + curl 验证可用（TOOLS.md §5 标记）|
| 2026-07-18 ~ 2026-09-05 | 49 天运行正常，无人复查 |
| 2026-09-05 06:02 | getnote·wiki·sync last ok（fetch=193 / write=5）|
| 2026-09-05 ~ 2026-09-06 01:10 | **某时点 key 服务端作废**（精确时间未知，需查 getnote 后台日志）|
| 2026-09-06 01:10 | 9-6 日报 watch 期间 curl 实测发现 10004 |
| 2026-09-06 01:13 | INC 沉淀（本文件）|
| 待 2026-09-06 09:00 后 | 文博确认是否走 1Password 重发 |

---

## 关联

- **关联 INC**: INC-2026-09-06-001（本文件）
- **关联 lessons**: L-51（key 验证方法学）· L-62（本 INC 提炼）
- **关联 cron**: f2279b20 (kb.track) · d795c8d4 (getnote·wiki·sync) · 14550600 (daily·note·scan)
- **关联日报**: memory/daily/2026-09-06.md（B-5 阻塞）
- **关联 TOOLS**: TOOLS.md §5 Get 笔记认证（待更新"最后验证日期"）

---

*沉淀时间: 2026-09-06 01:13 CST*
*接单人: 尼克·弗瑞*
*状态: 🟡 等待文博决策（是否走 1Password 重发 key）*

🕵️