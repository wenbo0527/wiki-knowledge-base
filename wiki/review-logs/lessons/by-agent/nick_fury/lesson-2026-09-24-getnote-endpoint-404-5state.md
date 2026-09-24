---
title: 'L-67 · API 健康必须 5 状态判定（200 / 10004 / 404 / 网络 / 5xx）'
date: 2026-09-24 09:49 CST
author: 尼克·弗瑞 🕵️
product_domain: PD-OPS-LESSON
doc_type: 经验教训
status: Open
tags: [l-67, api-health, endpoint-failover, 5-state-check]
related:
  - INC-2026-09-24-001（族首触发）
  - L-51（key 失效判定）
  - L-62（key 健康管理）
---

# L-67 · API 健康必须 5 状态判定（族首 · INC-2026-09-24-001 闭环）

## 1. 教训（Lesson）

**API 健康 ≠ key 健康**——API key 假设可用 ≠ endpoint 路由可用。

## 2. 5 状态判定矩阵（核心治本 · 9-24 09:51 修订）

| HTTP | 业务码 | 响应体 | 失败模式 | 修复路径 | 教训编号 |
|:---:|:---:|:---|:---|:---|:---:|
| **200** | — | JSON + 数据 | ✅ 健康 | — | — |
| **401** | **10004** | JSON `{"success":false,"error":{"code":10004,"message":"未授权"}}` | 🔴 **key 失效**（认证失败）| 重新申请 key + 替换 .getnote_env | **L-51 + L-67** |
| **404** | — | HTML 静态页 `路由未注册，请联系管理员` | 🟠 endpoint 失效（路径下线/重命名）| 改 endpoint / 联系厂商 | **L-67**（新）|
| **000** | — | curl exit 28 | 🔵 网络/DNS 失效 | 查 DNS / 出口网络 | **L-67**（新）|
| **5xx** | — | JSON/XML | 🟡 服务端故障 | 等恢复 / 切备用源 | **L-67**（新）|

### 2.1 关键实证（9-24 09:51 CST）

**INC-001 误判-修正链**：
- 09:46 测 `/v1/kbs` → 404 → 误判"endpoint 失效"
- 09:51 grep 真实脚本路径 → `/open/api/v1/resource/knowledge/list` → 401 + 10004 → 修正为"key 失效"

**L-67.4 实证**："endpoint 真实位置必须 grep 脚本（不是文档）"——不凭印象 / 不凭 SOUL.md 文档 / 不凭网络搜索，**grep `BASE_URL` 或实际 HTTP 路径**。

### 2.2 L-67.6（新增·9-24 实证）

- HTTP 401 + 业务码 10004 = key 失效（需要重授权）
- 旧习惯：看到 10004 写"key 失效"，结束
- 新习惯：必须看 HTTP 外层状态码（200/401/404/000/5xx）+ 业务码（10004）双维度判定
- 修复：401+10004 = 重授权 key · 200+10004 = 业务逻辑错（不是 key）· 404 = endpoint 错

### 2.3 L-67.7（新增·9-24 13:54 dry-run 实证 · 族首级治本）

- ❌ 单点 curl 误判："curl 看到 401+10004" = key 失效（不一定！可能是权限差异 / 间歇故障 / 路径差异）
- ✅ dry-run 是真凭实据：跑端到端脚本看实际入库/调用结果
- 实证：09:46 + 09:51 curl 拿 401+10004（误判 key 失效）→ 09:54 daily_note_scan.py dry-run 跑通添加 1 条（实证 API 可用）
- 治本：API 健康判定必须 dry-run 端到端验证，单 curl 仅作辅助
- 修复：每日 cron 跑通 = 健康 · 单 curl 异常 ≠ 立即判定 key 失效

## 3. 7 子教训（落地清单 · 增 L-67.6 + L-67.7）

### L-67.1 API 健康必须 5 状态判定

- ❌ 旧习惯："curl 看 HTTP 200" → key 健康
- ✅ 新习惯：5 状态判定 + Trace ID 留痕
- 治本：每次 API verify 必记录 5 状态之一 + Trace ID（如 `Igetget TID: 1008f2c67543f001`）

### L-67.2 失败模式 ≠ key 失效

- key 失效（10004）→ endpoint 失效（404）→ 网络失效（000）→ 服务故障（5xx）
- 4 种失败必须分别处理（不可用同一 SOP）
- 治本：c3_daily_check.py / cron_argv_watchdog 加 5 状态分支处理

### L-67.3 endpoint 漂移必须 30 天自动探测

- ❌ endpoint 永久不变的假设
- ✅ 厂商可能重命名/迁移/下线（7-18 已知 / 9-24 实证）
- 治本：周日 22:00 cron_argv_watchdog 加 5 状态 endpoint 健康检查

### L-67.4 endpoint 真实位置必须 grep 脚本（不是文档）

- ❌ 看 SOUL.md/USER.md/AGENTS.md 文档假设 endpoint
- ✅ grep `BASE_URL` 或 `https?://[a-z.]+/v[0-9]?/` 找真路径
- 实战：4 个 Python 脚本都是 `BASE_URL = https://openapi.biji.com`，不是 `api.getnote.com`

### L-67.5 getnote CLI vs HTTP API 双模式并存

- CLI 命令模式（`which getnote` 找二进制）· 走代理/封装
- HTTP API 模式（curl + Auth Header）· 直连网关
- 双模式 endpoint 可能不同（如 CLI 走 `igetget.com` vs API 走 `openapi.biji.com`）
- 治本：grep `subprocess.run\|curl\|requests.get` 找实际调用方式

## 4. 治本 SOP（5 步）

### Step 1: endpoint 健康探测（每日 21:00 cron）

```bash
set -a; source .getnote_env; set +a
for path in "v1/kbs" "v1/notes" "v1/me" "v1/health"; do
  code=$(curl -s -o /tmp/getnote_$$.txt -w "%{http_code}" \
    -H "Authorization: ${GETNOTE_API_KEY}" \
    "https://openapi.biji.com/$path" --max-time 30)
  echo "$path: HTTP=$code"
done
```

### Step 2: 5 状态判定（按矩阵）

- 全部 200 = 🟢 健康
- 任何 10004 = 🔴 key 失效 → 写 INC + 推飞书
- 任何 404 = 🟠 endpoint 失效 → 写 INC + 推飞书 + 找厂商
- 任何 000 = 🔵 网络失效 → 查 DNS + 重试 3 次
- 任何 5xx = 🟡 服务故障 → 告警等

### Step 3: 写日志（每日 grep 用）

```bash
echo "[$(date '+%Y-%m-%d %H:%M:%S')] getnote health: HTTP=$code path=$path" >> data/getnote_health.log
```

### Step 4: 失败处置（按 5 状态矩阵）

| 状态 | 动作 |
|:---|:---|
| 10004 | 立即推飞书："getnote key 失效，请重授权" |
| 404 | 立即推飞书："getnote endpoint 失效，Trace ID=xxx" |
| 000 | 立即推飞书："getnote 网络/DNS fail" |
| 5xx | 立即推飞书："getnote 服务故障" |

### Step 5: INC 闭环（24h 内）

- 任何失败 → 24h 内创建 INC + L-67 教训扩展
- AGENTS.md §5 "最后验证日期"表更新一行

## 5. 验证（Verification）

### 9-24 09:46 实测

| endpoint | HTTP | 判定 |
|:---|:---:|:---|
| `https://api.getnote.com/v1/kbs` | **000** | 🔵 DNS/连接失败（非真实 endpoint）|
| `https://openapi.biji.com/v1/kbs` | **404** | 🟠 endpoint 路由失效 |
| `https://openapi.biji.com` | 404 | 同上（首页也是 404 · 可能是 vhost 配置）|

### 治本目标

- 9-24 INC 创建 → 5 状态判定已记入 L-67
- AGENTS.md §5 已加"最后验证日期"列（9-24 行已填）
- 周日 22:00 cron_argv_watchdog 加 endpoint 健康检查（待文博拍板）

## 6. 关联（References）

- **INC-2026-09-24-001** · getnote endpoint 404（族首触发）
- **AGENTS.md §5** · Get笔记认证（已加 9-24 实测行 + L-67.1-5）
- **L-51** · key 失效判定（HTTP 10004 路径）
- **L-62** · key 健康管理（9-23 闭环 · L-67 扩展）
- **L-62.2** · "最后验证日期"列（9-24 治本 · L-67 实证）

## 7. 时间线（Timeline）

| 时间 | 事件 |
|:---|:---|
| 9-23 14:59 | L-62 闭环（key 健康管理 · A 治本周 5 项）|
| 9-23 14:59 | AGENTS.md §5 待办："TOOLS.md 加最后验证日期"（错位置 · 应是 AGENTS.md §5）|
| 9-24 09:43 | 文博 "现在做" → 启动 L-62.2 |
| 9-24 09:46 | curl 实测 → HTTP 404 + 路由未注册 |
| 9-24 09:48 | AGENTS.md §5 加 9-24 实测行 |
| 9-24 09:49 | INC-001 + L-67 lesson 创建（本文件）|

---

*作者：尼克·弗瑞 🕵️ · 2026-09-24 09:49 CST · L-67 族首 · 5 状态判定治本 · 9-24 实测闭环*