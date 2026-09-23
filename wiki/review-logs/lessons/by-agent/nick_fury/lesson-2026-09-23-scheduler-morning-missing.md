# L-64 · OpenClaw cron scheduler 早上时段失活治本（2026-09-23 立）

> **状态**：🟡 Open（INC-2026-09-23-002 闭环中）
> **作者**：尼克·弗瑞 🕵️
> **关联 INC**：INC-2026-09-23-002
> **隶属族**：L-13 / L-52 扩展

---

## 教训

**OpenClaw cron scheduler 早上时段静默失活是可检测且可预防的**。9-19/9-20 连续 2 天早上 8:30/9:00 cron 全部未触发，但 daemon 仍活——是早上时段触发逻辑失效，不是 daemon 死亡。

## 5 子教训

| # | 教训 | 落地 |
|:---:|:---|:---|
| **L-64.1** | **早上 7:55 加 heartbeat 验证 cron**（必跑 + 飞书报告）| 新建 cron `nick_morning_heartbeat` (7:55 daily) |
| **L-64.2** | **cron_argv_watchdog 加"早上时段专项检查"** | 周日 cron 加 8:00-9:00 段 cron 列表 + last run 校验 |
| **L-64.3** | **Mac sleep 必 disable（系统级）** | `caffeinate -d` 或 系统设置 → 节能 → 防止显示器关闭时电脑进入睡眠 |
| **L-64.4** | **scheduler 失活 ≥7 天必 INC（L-52 治本扩展）** | 已加，待 cron_argv_watchdog 周日 cron 跑前 |
| **L-64.5** | **C-3 告警加"scheduler state"字段**（区分 daemon 死 vs 早上失活） | c3_daily_check.py 升级 |

## 根因（来自 INC-2026-09-23-002）

| 假设 | 验证方法 | 状态 |
|:---|:---|:---:|
| 设备 sleep 覆盖早上 8-9 | `pmset -g log | grep Sleep` | ⏳ 待查 |
| OpenClaw scheduler bug | scheduler 源码 review | ⏳ 待查 |
| 时区 / DST 问题 | `date` + scheduler 时区配置 | ⏳ 待查 |

## 可执行版

- ✅ 每天 7:55 跑 `nick_morning_heartbeat.py`（写"good morning"文件 + 飞书报告）
- ✅ 8:30 cron 失活 → 立即飞书告警（不等 21:00 ALERT）
- ✅ cron_argv_watchdog 周日 cron 加"早上时段专项检查"
- ✅ Mac `caffeinate -d` 防止 sleep（开机自动启）

## 可验证版

- 早上 7:55 后 grep `last morning heartbeat` 应在 24h 内
- 早上 8:30 cron 失活 → 9:00 前应收到飞书告警
- 每周日 22:00 后 grep `last scheduler morning check` 应在 7 天内

---

*最后更新：2026-09-23 13:57 CST*
*关联 INC-2026-09-23-002*