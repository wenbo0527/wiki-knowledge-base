# L-63 · daily·report·c3 重复 cron 清理（2026-09-23 闭环）

> **状态**：✅ Closed（2026-09-23 13:55 CST 闭环）
> **作者**：尼克·弗瑞 🕵️
> **关联 INC**：INC-2026-09-23-001
> **隶属族**：L-13（OpenClaw 原生优先）扩展

---

## 教训

**OpenClaw cron 同一脚本只能配 1 个 cron**。复制 argv 必先 disable 原 cron，否则：
- ❌ 资源浪费 2x（同脚本跑 2 次）
- ❌ scheduler 失活时无法定位真因（"哪个 cron 失活"模糊化）
- ❌ 日报告警 C-3 ratio 数据失真（双跑触发 ALERT 阈值翻倍）

## 5 子教训

| # | 教训 | 落地 |
|:---:|:---|:---|
| **L-63.1** | scripts 改造必 grep 全集 argv（防 L-34 复发） | cron edit 前 `grep -l argv` |
| **L-63.2** | cron disable 必 verify（看 enabled 字段 + diagnostic summary） | `openclaw cron show <id>` 立即 verify |
| **L-63.3** | 同一脚本 1 个 cron（除非有意识地分时段） | AGENTS.md §0.5 cron 配置铁律 |
| **L-63.4** | 9-14 提的 P0 阻塞不能拖过 7 天（这次 9 天） | L-31 路径守扩展 |
| **L-63.5** | cron list grep 同名必查 duplicate | `openclaw cron list | grep -c "<name>"` 应 = 1 |

## 根因

- 7-15 INC-001 修复 OpenClaw cron 时**误复制**两个 cron（同一脚本 argv）
- 9-14 提的 P0 阻塞 #2（重复 cron）持续 9 天未 disable
- L-13 OpenClaw 原生优先被破坏

## 修复实证

```bash
openclaw cron disable 929a8003-b79c-4457-b22d-bc565c873a1a
# → enabled: false ✅
```

## 可执行版

- ✅ cron add 前 `openclaw cron list | grep "<name>"` 看是否已存在
- ✅ cron edit 后必 verify enabled 字段
- ✅ 7 天内未 disable 的重复 cron → 自动写 INC + lesson

## 可验证版

- `openclaw cron list | grep -c "daily·report·c3"` 应 = 1
- AGENTS.md §0.5 同步加 L-63 守则

---

*最后更新：2026-09-23 13:56 CST*