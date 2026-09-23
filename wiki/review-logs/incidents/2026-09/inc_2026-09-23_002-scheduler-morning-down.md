# INC-2026-09-23-002 · OpenClaw cron scheduler 早上 8-9 时段失活 2 天

> **状态**：🟡 Investigating（2026-09-23 13:57 CST 立）
> **作者**：尼克·弗瑞 🕵️
> **优先级**：🔴 P0 Critical（影响所有日报类 cron + 完稿率数据）
> **关联 lessons**：L-64（待写）/ L-13（OpenClaw 原生优先）

---

## 现象

OpenClaw cron scheduler **早上 8:00-9:00 时段**连续 2 天失活：

| cron | 计划时间 | last run | 状态 |
|:---|:---|:---|:---|
| `34b6cbb0` morning·daily | 8:30 daily | **2026-09-18 08:30:00** | 🔴 **失活 2 天**（9-19/9-20 未触发）|
| `95048ce2` rss.daily | 8:30 daily | **2026-09-18 08:30:00** | 🔴 **失活 2 天** |
| `8f14728b` tech·briefing | 8:35 daily | **2026-09-18 08:35:00** | 🔴 **失活 2 天** |
| `4367285d` etf.hegang.report | 8:35 daily | **2026-09-18 08:35:00** | 🔴 **失活 2 天** |
| `cf8e874c` daily·report·c3 | 9:00 daily | **2026-09-18 09:00:00** | 🔴 **失活 2 天** |

**但 cron daemon 仍活**：
- `955be249` rss.collect（1:00 daily）：2026-09-19 01:00 ✅ 跑通
- `2034ab01` bestpractice.daily（23:00 daily）：2026-09-19 23:00 ✅ 跑通

→ scheduler daemon 正常，**早上 8-9 时段触发失败**。

## 根因（待调研）

**假设**：
1. 设备 sleep 时段覆盖早上 8-9（Mac 进入 sleep → cron 跳过）
2. OpenClaw scheduler bug（早上时段触发逻辑失效）
3. 时区切换问题（CST 时区在 8-9 时段有 DST 边界）

## 修复（即时）

| # | 步骤 | 状态 |
|:---:|:---|:---:|
| 1 | 文博拍板：是否 disable Mac sleep（系统级）| ⏳ 待文博 |
| 2 | 加 heartbeat 验证 cron（每日 7:55 必跑）| ⏳ 待 A1 闭环 |
| 3 | scheduler 失活 ≥7 天必 INC（L-52 治本扩展）| ⏳ |
| 4 | 9-19/9-20 早报补推（A5）| 🟡 进行 |

## 影响

- 9-19/9-20 早报全停 · memory/daily 真空
- C-3 ALERT 完稿率 0% 数据失真（scheduler 失活导致脚本未跑）
- 推送历史断裂（9-19/9-20 0 文件）

## 教训

- **L-64**：OpenClaw cron scheduler 早上时段必加 heartbeat（防静默失活）
- **L-64.x**：待本 INC 闭环后扩展

---

*最后更新：2026-09-23 13:57 CST*
*根因调研中*