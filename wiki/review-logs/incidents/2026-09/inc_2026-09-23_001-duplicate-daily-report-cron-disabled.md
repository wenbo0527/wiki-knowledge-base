# INC-2026-09-23-001 · daily·report·c3 重复 cron disable

> **状态**：✅ Closed（2026-09-23 13:55 CST 闭环）
> **作者**：尼克·弗瑞 🕵️
> **优先级**：🔴 P0（资源浪费 + 失活时无法定位真因）
> **关联**：INC-2026-09-14-001 / L-66（待写）

---

## 现象

`daily·report·c3` 有 **2 个 cron 跑同一个脚本**（`scripts/c3_daily_check.py`）：
- `cf8e874c-06b5-4ee0-abd9-c22baeb7ae9d` — schedule `0 9 * * *` Asia/Shanghai
- `929a8003-b79c-4457-b22d-bc565c873a1a` — schedule `0 21 * * *` Asia/Shanghai（**重复**）

每天早上 9:00 + 晚上 21:00 各跑一次同样的脚本 → **资源浪费 2x**。
当 scheduler 失活时（如 9-19/9-20 早上 8:30 失活），无法定位"是哪个 cron 真因"，调试时间翻倍。

## 根因

- 7-15 INC-001 修复 OpenClaw cron 时**误复制**两个 cron（同一脚本 argv）
- 9-14 提的 P0 阻塞 #2（重复 cron）持续 9 天未 disable
- L-13 OpenClaw 原生优先被破坏（应该 1 个 cron → 实际 2 个）

## 修复

```bash
openclaw cron disable 929a8003-b79c-4457-b22d-bc565c873a1a
# 验证
openclaw cron show 929a8003-b79c-4457-b22d-bc565c873a1a | head -6
# → enabled: false ✅
```

## 验证

- ✅ `929a8003` enabled = false（已 disable）
- ✅ `cf8e874c`（9:00）仍 enabled = true（保留主 cron）
- ✅ OpenClaw cron list 不再重复 daily·report·c3

## 教训

- **L-63**：OpenClaw cron 同一脚本只能配 1 个 cron · 复制 argv 必先 disable 原 cron
- **L-63.1**：scripts 改造必 grep 全集 argv（防 L-34 复发 · 7-15 教训）
- **L-63.2**：cron disable 必 verify（看 enabled 字段 + diagnostic summary）

---

*最后更新：2026-09-23 13:55 CST*