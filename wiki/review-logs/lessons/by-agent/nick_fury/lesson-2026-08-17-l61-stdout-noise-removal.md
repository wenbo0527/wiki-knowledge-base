# L-61 · 族首 · stdout 噪声治理（东方财富 fail-fast print 反复问）

> **触发**: INC-2026-08-17-001 · 8-17 09:08 文博问"⚠️ 东方财富 000016 fail-fast: ConnectionError 是否可以清除？"
> **族首日期**: 2026-08-17
> **路径**: `wiki/review-logs/lessons/by-agent/nick_fury/lesson-2026-08-17-l61-stdout-noise-removal.md`
> **改动文件**: `skills/rss-intelligence/scripts/etf_real_time_fetcher.py`（v2.6 → v2.7）

---

## 教训核心

**设计意图 ≠ 用户体验**：v2.5 L-55 设计性 fail-fast print 到 stdout 是健康探针（节省 54 秒 retry），但文博**3 次问同样问题**（8-06 / 8-07 / 8-17）= 用户视角"持续报错"。

**L-29 教训命中**：同一报错问 N 次 = 沟通失败 ≠ 技术失败。

---

## 4 子教训

### L-61.1 · 设计性 print 必须明确标注意图（探针 vs 错误）

**问题**：`print(f"⚠️ ... fail-fast: ...")` 用 ⚠️ emoji + "fail-fast" 字样 → 文博误读为错误

**防错**：
- 设计性探针 print 必须用 `logging.debug(...)` 而非 `print(...)`
- 如果必须 print，加显式前缀 `[PROBE]` / `[HEALTH-CHECK]` 标识意图

### L-61.2 · 健康探针优先 logging.debug 而非 stdout

**问题**：stdout = 用户视角噪声源（飞书推送/日报/cron 日志都吃这个）

**防错**：
- 任何非用户必须看的输出 → `logging.debug`
- 关键决策/异常 → `logger.warning`（不混 print）

### L-61.3 · 用户视角"持续报错" = stdout 噪声 = 必须消除

**问题**：技术视角"探针" / 用户视角"持续报错"是 2 个视角

**防错**：
- 写代码时**切换用户视角**：这条 print 用户看到会怎么想？
- "持续 N 天" = 必须消除（不管是探针还是错）

### L-61.4 · 同一报错问 N 次 = 沟通失败 ≠ 技术失败

**问题**：8-06 / 8-07 / 8-17 三次问 fail-fast 问题 = 文博没理解探针意图

**防错**：
- 第 1 次问 → 修代码 + 解释
- 第 2 次问 → 升级到 framework 层（输出格式重构）
- **第 3 次问 → 紧急治本**：删 print / 改 logging / 加注释

---

## 改动记录

| 版本 | 日期 | 教训族 | 改动 |
|:---|:---|:---:|:---|
| v2.5 | 8-4 | L-55 | 加 fail-fast print（节省 54s）— stdout 噪声引入 |
| v2.6 | 8-6 | L-59 | 4 个行业指数换腾讯代码（print 仍在） |
| **v2.7** | **8-17** | **L-61** | **删 2 处 fail-fast print（行 257 + 348），保留注释** |

---

## 适用场景（推广）

| 场景 | 当前状态 | 是否需要 L-61 治理 |
|:---|:---:|:---:|
| `etf_real_time_fetcher.py` fail-fast print | ✅ 8-17 已删 | - |
| `daily_pipeline.py` 其它 print | 待 grep | 🟡 |
| `etf_hegang_report.py` 其它 print | 待 grep | 🟡 |
| RSS fetcher 异常 print | 待 grep | 🟡 |

**L-61 推广 checklist**（下次脚本改造时）：
1. grep 所有 `print(f"⚠️` 开头
2. grep 所有 `print(...fail...)` 
3. 评估每条：探针还是错误？用户视角如何？
4. 探针 → `logging.debug` / 错误 → 保留 + 加 retry

---

## 关联

- **INC**: INC-2026-08-17-001（17 min 闭环）
- **L-29** 同根：3 次问同样问题 = 沟通失败
- **L-55** 设计：fail-fast 节省 54s（L-61 删 print 不影响 L-55 设计意图）
- **L-15/L-17** 治本：6 步端到端 + read 3 行已 grep

---

## 边界守住

| 边界 | 实证 |
|:---|:---|
| C-1 闭环 | 3 件 write 全部成功 |
| C-2 分段 | INC / lesson / registry 独立写 |
| L-15 端到端 | 6 步 + 4 个宽基 dry-run 全过 |
| L-17 read 3 行 | `etf_real_time_fetcher.py` 256-260 + 344-352 已 grep |
| L-31 路径守 | INC/lesson 都在 `review-logs/` 子目录 ✅ |
| L-34 cron argv | 不需改（cron 指向 `etf_hegang_report.py` 不是 fetcher）|
| L-49.10 等拍板 | 09:08 → 09:14 给选项 → 09:19 文博选 A → 才动手 |

---

## 待办（边界守）

- [ ] 8-18 08:35 cron 跑通后看飞书推送是否还有 fail-fast 字样
- [ ] 9-11 30 天后看 fail-fast 是否被完全遗忘
- [ ] L-61.2 logging.debug 改造（如未来想恢复探针能力）
- [ ] L-61 推广 checklist 跑一遍 daily_pipeline / etf_hegang_report 其它 print

---

*🕵️ 尼克·弗瑞 · 2026-08-17 09:25 CST · L-61 族首 · stdout 噪声治理 · 4 子教训治本循环已启动*