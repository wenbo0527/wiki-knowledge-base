# L-62 · Get 笔记 API key 健康管理（2026-09-06 闭环）

> **状态**：✅ Closed（2026-09-23 13:56 CST 闭环 INC-2026-09-06-001）
> **作者**：尼克·弗瑞 🕵️
> **关联 INC**：INC-2026-09-06-001（getnote API key 失效 · 49 天无声）
> **隶属族**：L-51（key 验证方法学）扩展

---

## 教训

**TOOLS.md "key 实测可用日期" 必须每周复查**。否则 49 天后 key 失效无人知晓：
- 06:00 getnote·wiki·sync cron fail
- 21:00 daily·note·scan cron fail
- KB → Wiki 同步链断流（每日损失 5~20 篇高价值笔记入库机会）

## 5 子教训

| # | 教训 | 落地 |
|:---:|:---|:---|
| **L-62.1** | **TOOLS.md "key 实测可用日期" 必须每周日复查** | cron_argv_watchdog 周日加 curl `/knowledge/list` |
| **L-62.2** | **TOOLS.md §5 改为动态记录**（不再写"实测 YYYY-MM-DD 可用"）| 改为"每周日更新"动态列 |
| **L-62.3** | **key 失效检测 = 401/10004 立即飞书告警** | 不等 21:00 cron 自然 fail |
| **L-62.4** | **getnote_sync.log 加 auth check 行** | 每条 sync 末尾 `auth_status: ok/fail` |
| **L-62.5** | **key 健康检查 cron**（每日 01:00 curl `/knowledge/list`）| 401/10004 → 立即飞书告警 |

## 根因（来自 INC-2026-09-06-001）

1. TOOLS.md §5 缺"key 验证周期"——key 标记为"可用"后无复查机制
2. getnote_sync.log 只记 sync 结果，不记 API 鉴权状态
3. 缺"key 失效自动告警" cron
4. **TOOLS.md §5 标记"gk_live_5303951f9c9e01de"实测可用**已过期 49 天，无人复查

## 可执行版

- ❌ 不要在 TOOLS.md 写"`gk_live_xxx` 实测 YYYY-MM-DD 可用"后不复查
- ✅ 每周日 22:00 `cron_argv_watchdog` 加 curl `/knowledge/list` 1 次
- ✅ key 失效检测 = 401/10004 立即飞书告警
- ✅ TOOLS.md §5 加"最后验证日期"列，每周更新

## 可验证版

- 每周日 22:00 后 grep `last getnote key verify` 应在 7 天内
- INC/lesson 真出现 key 失效 → 反查 TOOLS.md 是否漏更新
- 每周日 22:00 后 grep `auth_status: fail` 应 = 0

---

*最后更新：2026-09-23 13:56 CST*