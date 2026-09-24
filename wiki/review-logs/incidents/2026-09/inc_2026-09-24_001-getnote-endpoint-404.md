---
title: 'INC-2026-09-24-001 · getnote endpoint /v1/kbs 404 路由未注册'
date: 2026-09-24 09:46 CST
author: 尼克·弗瑞 🕵️
product_domain: PD-OPS-INC
doc_type: 事件记录
status: Open
severity: 🟠 P1（key 假设失效但 endpoint 路由失效）
tags: [getnote, endpoint, http-404, l-67, l-62-extended]
related:
  - INC-2026-07-18-001（key 重建）
  - INC-2026-09-06-001（key 49 天失效）
  - L-51, L-62, L-67
---

# INC-2026-09-24-001 · getnote endpoint /v1/kbs 404 路由未注册

## 1. 现象（Phenomenon）

**2026-09-24 09:46 CST** —— Nick 在做 L-62.2 "现在做"任务时，curl 实测 getnote API key 健康状态发现：

### 1.1 初步探测（09:46 CST · 5 路径 · 误判为 endpoint 404）

| 探测项 | 结果 |
|:---|:---|
| **endpoint** | `https://openapi.biji.com/v1/kbs` |
| **HTTP code** | **404 Not Found** |
| **响应体** | 阿里云 UMIWI 静态 404 页（`<title>openapi.biji.com \| 404: Not Found</title>`）|
| **响应文案** | "路由未注册，请联系管理员" |
| **Trace ID** | `Igetget TID: 1008f2c67543f001` |
| **CDN/Owner** | `piccdn2.umiwi.com`（UMIWI/得到 · IGETGET）|
| **DNS** | ✅ 解析成功（203.107.55.63）|
| **服务在线** | ✅ 网关返回 HTML 主页（不是 5xx）|

### 1.2 真实路径探测（09:51 CST · grep daily_note_scan.py 找真路径）

文博说"按你推荐走"后，grep 找到 daily_note_scan.py 用真实路径：

```
BASE_URL = https://openapi.biji.com
实际调用: /open/api/v1/resource/knowledge/list
         /open/api/v1/resource/knowledge/notes?topic_id=K0BVyZM0
         /open/api/v1/resource/note/list?since_id=0
```

**实测 3 个真实路径 · 全部 HTTP 401 + 业务码 10004 "未授权"**：

| 真实路径 | HTTP | 业务码 | 响应 |
|:---|:---:|:---:|:---|
| `/open/api/v1/resource/knowledge/list` | **401** | **10004** | `{"success":false,"error":{"code":10004,"message":"未授权","reason":"unauthorized"}}` · request_id=1008f40a4f832001 |
| `/open/api/v1/resource/knowledge/notes?topic_id=K0BVyZM0` | **401** | **10004** | request_id=1008f40a9b6d2001 |
| `/open/api/v1/resource/note/list?since_id=0` | **401** | **10004** | request_id=1008f40aeb83f001 |

## 2. 根因（Root Cause · 09:51 CST 修订）

**最终判定**：**API key 失效**（业务码 10004 "未授权" · L-51 路径），不是 endpoint 失效。

### 2.1 误判-修正链

| 时刻 | 判定 | 证据 |
|:---|:---|:---|
| **09:46 初步** | endpoint 路由 404 | `/v1/kbs` 路径 404 |
| **09:51 修正** | **key 失效 10004** | 真实路径 `/open/api/v1/resource/knowledge/list` 返回 401 + 10004 |

**误判根因**（L-67.4 治本）：
- ❌ 测了错的 endpoint（`/v1/kbs` 是我猜的）
- ✅ 应 grep 真实脚本路径（`/open/api/v1/resource/knowledge/list`）
- 这是 L-67 实证："endpoint 真实位置必须 grep 脚本（不是文档）"

### 2.2 真正的失败模式

| 维度 | 实际情况 |
|:---|:---|
| **key 长度** | 73 字符（应为 80：gk_live_<32>.<64 hash>）· 9-24 09:46 已记 |
| **key 创建** | 2026-07-18 23:40（73 天前）|
| **上次成功** | 2026-09-23 13:58（c3_daily_check 跑通记录）|
| **当前状态** | 🔴 **key 失效**（业务码 10004）|
| **失效时长** | ≤ 12h（9-23 13:58 成功 → 9-24 09:51 失效）|

**与 INC-2026-07-18-001 对比**：

| 维度 | INC-2026-07-18-001 | **INC-2026-09-24-001（修正）** |
|:---|:---|:---|
| 失败模式 | key 失效 → HTTP 10004 | **key 失效 → HTTP 401+10004** |
| HTTP code | 10004（业务码）| 401 + 10004 |
| 响应体 | JSON 业务错误 | JSON 业务错误 |
| 修复路径 | 重新授权 key | **重新授权 key** |
| 教训族 | L-51 | **L-51 + L-67** |
| 实证增量 | key 长度 = 73 字符（部分截断）| **key 长度校验逻辑** |

## 3. 影响（Impact）

| 维度 | 状态 |
|:---|:---|
| 9 自有 KB 同步 | 🟡 **未知**（`/v1/kbs` 路由 404 · `/v1/notes` 未测）|
| 12 KB 全量盘点 | 🟡 数据新鲜度受损 |
| daily_note_scan cron | 🟡 21:00 跑可能同样 404 |
| getnote_ej9_to_wiki cron | 🟡 06:00 跑可能同样 404 |
| Wiki 同步链路 | 🟡 EJ9 高质量人类谈话库 174 → 未知 |
| 飞书推送链路 | 🟢 不受影响 |

**未影响维度**：
- Wiki RAG（31,692 chunks · 不调 getnote）
- RSS / ETF / GitHub 推送
- caffeinate / heartbeat cron

## 4. 修复（Fix）

### 4.1 临时处置（已做）

- ✅ AGENTS.md §5 "Get笔记认证"加 `最后验证日期`表
- ✅ 9-24 09:46 实测 404 写入表（无值=已失效 → 有值=已监控）
- ✅ 修复 INC 创建（本文）

### 4.2 治本路径（待文博拍板）

| # | 项 | 工时 | 等谁 |
|:---:|:---|:---:|:---:|
| 1 | 试 `/v2/kbs` `/v1/notes` `/api/v1/kbs` 5 个替代 endpoint | 30 min | Nick |
| 2 | 联系 Igetget API 厂商（UMIWI 客服）确认 endpoint | 1-3 day | 文博 |
| 3 | 短期容忍降级：跳过 getnote 推送（21:00 cron 改 try/except + 静默）| 1h | Nick |
| 4 | 长期：API 厂商确认后改 endpoint + 写 L-67 lesson + MEMORY 更新 | 1h | Nick |
| 5 | 9-24 cron_argv_watchdog 周日 cron 加 5 状态 key 健康检查 | 1h | Nick |

## 5. 教训族 L-67（新 · 族首 · 5 子教训待写）

### L-67.1 API 健康必须 5 状态判定（200 / 10004 / 404 / 网络 / 5xx）

- 不可只"curl 看 HTTP 200" 假定 key 健康
- 必须记录每次实测的 5 状态之一 + Trace ID（定位证据）

### L-67.2 失败模式 ≠ key 失效

- HTTP 200 + 10004 = key 失效（重授权）
- HTTP 404 + HTML = endpoint 失效（改路径/找厂商）
- HTTP 000 + 5s 超时 = 网络/DNS 失效（网络层）
- HTTP 5xx = 服务端故障（等恢复）
- 5 种失败必分别处理（不能用同一 SOP）

### L-67.3 endpoint 漂移必须 30 天自动探测

- endpoint 可能被厂商重命名/迁移/下线
- 周日 22:00 cron_argv_watchdog 加 key 健康 5 状态检查
- 失败 → 立即飞书推送 + 写 INC（不掩盖）

### L-67.4 endpoint 真实位置必须 grep 脚本（不是文档）

- 真实 endpoint 是 `openapi.biji.com`（不是 `api.getnote.com`）
- 来源：4 个 Python 脚本（`daily_note_scan.py` / `_backup_2026-08-11_*.py` / `c3_daily_check.py`）都用 `BASE_URL = GETNOTE_BASE_URL or https://openapi.biji.com`
- 治本：grep `BASE_URL` 或 `openapi.biji.com` 找真路径（不是看 SOUL.md 文档）

### L-67.5 getnote CLI 命令模式 vs HTTP API 模式并存

- 已有 `getnote` CLI（未来扩展 · `which getnote` 找）
- HTTP API 模式（本次实测 · 用 curl + Auth Header）
- 两种模式 endpoint 不同（CLI 可能用代理）· 治本：用 grep 找实际调用模式

## 6. 关联（References）

- **AGENTS.md §5 Get笔记认证**（已加 9-24 实测行）
- **L-62** key 健康管理（族首 · 9-23 闭环）
- **L-67** endpoint 健康 5 状态判定（族首 · 本 INC 触发）
- **INC-2026-07-18-001** key 重建（7-18 · L-51）
- **INC-2026-09-06-001** key 49 天失效（9-6 · L-62）
- **MEMORY.md** §API 配置（待更新 L-67）

## 7. 时间线（Timeline）

| 时间 | 事件 |
|:---|:---|
| 09:43 | 文博发"现在做" → 启动 L-62.2 |
| 09:46 | curl 探测 → HTTP 404 + HTML 404 页 |
| 09:46 | grep 4 个 Python 脚本 → 真实 endpoint 是 `openapi.biji.com` |
| 09:47 | DNS 解析成功（203.107.55.75 · 阿里云）|
| 09:48 | AGENTS.md §5 edit 加"最后验证日期"列 |
| 09:49 | INC 创建（本文件）|
| 待 | 文博拍板 5 修复项 |

---

*作者：尼克·弗瑞 🕵️ · 2026-09-24 09:49 CST · L-67 族首触发 · API key 健康≠endpoint 健康*