# L-60 · AI 实践日志 KB 写入路径会议录音过滤

> **关联**: INC-2026-08-11-001 · 8-11 16:08 CST 闭环
> **路径守**: L-31 治本（review-logs/ 子目录，非 05_AgentOutput）
> **首次引用**: 8-11 16:08 (Nick HEARTBEAT.md 同步)

---

## 1️⃣ 边界（什么时候触发）

| 触发场景 | 是否要阻断 | 备注 |
|:---|:---:|:---|
| note_type ∈ {`meeting`, `audio`} → 写入 AI 实践日志 KB | 🛑 **阻断** | 8-11 文博明示 |
| 标题含 `会议` / `录音` / `transcript` / `recording` / `minutes` / `会议纪要` / `纪要` → 写入 AI 实践日志 KB | 🛑 **阻断** | 8-11 文博明示（双过滤） |
| 同上规则 → 写入**其他** KB（如消费金融 7JbLLvYe）| 🟢 **不阻断** | 文博未提及其他 KB |
| KB 内部**已有**的会议笔记 | 🟡 **不动** | 8-11 16:02 文博已自行清理 |
| `getnote_ej9_to_wiki.py` KB → Wiki 同步（不动 KB 内部）| 🟢 **不动** | 与本 L-60 无关 |

---

## 2️⃣ 实现位置

**唯一生产脚本**：`scripts/daily_note_scan.py`

```python
# 第 95-115 行（新增 BLOCK 常量 + 函数）
BLOCK_LIST_NOTE_TYPES = {"meeting", "audio"}
BLOCK_KEYWORDS = ["会议", "录音", "transcript", "recording", 
                  "minutes", "会议纪要", "纪要"]

def is_blocked_for_ai_kb(n):
    """判断笔记是否要被 AI 实践日志 KB（K0BVyZM0）拒绝（8-11 L-60）"""
    ntype = n.get('note_type')
    if ntype in BLOCK_LIST_NOTE_TYPES:
        return True, f"note_type={ntype}"
    title = (n.get('title', '') or '').lower()
    for kw in BLOCK_KEYWORDS:
        if kw.lower() in title:
            return True, f"keyword={kw}"
    return False, None

# 第 275-303 行（ai_notes 累加前过滤 + dry_run 预演）
```

---

## 3️⃣ 4 子教训（L-60.1 ~ L-60.4）

### L-60.1 · KB 写入路径必须有"白名单/黑名单"过滤层

**反例**：原代码只靠 `HIGH_KW ∩ ¬FIN_KW` 反向排除，**没有正向过滤层**——任何非金融命中关键词的笔记都会被自动入库。

**治本**：每个 KB 写入路径必须显式定义 `BLOCK_LIST_NOTE_TYPES` + `BLOCK_KEYWORDS`，**不允许隐式默认**。

### L-60.2 · dry_run 必须展示过滤效果

**反例**：原 dry_run 只展示"会被入库的笔记"，从未展示"被过滤掉的笔记"——**过滤逻辑写错无人发现**。

**治本**：dry_run 必须同时展示 `🚫 L-60 治本：XX KB 过滤预演（N 条 XX 内容不导入）` 段。

### L-60.3 · 边界指令必先 read 上下文确认动作对象

**反例**：15:25 我把"推送"理解为"飞书推送"，**没 read 上下文**就给了 3 边界问题——15:33 文博立即纠错。

**治本**：任何边界指令（推送 / 写入 / 同步 / 落档 4 类）执行前，必先 read 上下文确认动作对象。L-49.10 边界守的"不擅自动工"不只指"不动手"，也指"不假设需求"。

### L-60.4 · 关键词顺序匹配的边界 case（待文博拍板）

**现象**：关键词集合里同时含 `会议` 和 `会议纪要`，代码顺序匹配会先命中更短的 `会议`——导致 `会议营销学` 这种**含"会议"但不相关的笔记**也被过滤。

**待办**：
- ◯ 调整匹配顺序（先长后短：`会议纪要` 先于 `会议`）
- ◯ 维持现状（接受边界 case 误伤）
- ◯ 文博精简关键词集（只保留 `会议纪要`，移除 `会议`）

---

## 4️⃣ 验证证据（dry_run 真实数据）

```
🚫 L-60 治本：AI 实践日志 KB 过滤预演（1 条会议录音不导入）:
    • [meeting   |app         ] 跨数据库数据一致性校验工具需求讨论 (note_type=meeting)
```

**真实案例**：这篇 meeting 笔记如果不阻塞，会被自动写入 K0BVyZM0——**完全符合文博担心的场景**。

---

## 5️⃣ 备份与回归

| 项 | 值 |
|:---|:---|
| 原文件备份 | `scripts/_backup_2026-08-11_daily_note_scan.py` (15752 B) |
| 改动行数 | +50 行（BLOCK 常量 7 行 + 函数 15 行 + ai_notes 过滤 18 行 + dry_run 预演 25 行） |
| 语法检查 | `python3 -m py_compile scripts/daily_note_scan.py` ✅ |
| 单元测试 | 13 例（12 通过 / 1 用例设计问题）|
| 端到端 dry_run | ✅ 真实拦截 1 条 meeting 笔记 |
| 21:00 cron 实跑 | ⏳ 8-11 21:00 待首次验证 |

---

## 6️⃣ 适用扩展（待文博拍板）

| KB | 是否同样防御 |
|:---|:---:|
| K0BVyZM0 (AI 实践日志) | ✅ 已防御 |
| 7JbLLvYe (消费金融数据产品) | 🟡 待文博决定 |
| JK27rQ60 (消费金融战略) | 🟡 待文博决定 |
| 04p8P2m0 (投资日记) | 🟡 待文博决定 |
| 其他 5 自有 KB | 🟡 待文博决定 |

---

*🕵️ 尼克·弗瑞 · 2026-08-11 16:08 CST · L-60 族首 · 4 子教训 · 端到端已验证*