# INC-2026-08-17-001: 东方财富 fail-fast 探针 stdout 噪声（3 次反复问）

> **数据截止**: 2026-08-17 09:08 CST
> **触发**: 文博 09:08 "⚠️ 东方财富 000016 fail-fast: ConnectionError 是否可以清除？"
> **节点**: 09:08 接单 → 09:14 实证（read fetcher + dry-run）→ 09:19 文博选 A → 09:23 改 + 验证 → 09:25 闭环
> **耗时**: 17 min
> **教训族**: **L-61 族首**（stdout 噪声治理）

---

## 现象（3 次反复问）

| 时间 | 文博原话 | 报错 index |
|:---|:---|:---|
| **8-06 09:11** | `⚠️ 东方财富 000300 fail-fast: ConnectionError` | 沪深300 |
| **8-07 08:48** | `⚠️ 东方财富 000905 fail-fast: ConnectionError 还是在 请定位一下` | 中证500 |
| **8-17 09:08** | `⚠️ 东方财富 000016 fail-fast: ConnectionError 是否可以清除？` | 上证50 |

**L-29 教训命中**：**3 次问同样问题 = 沟通失败**，不是修代码问题。

---

## 根因（双层）

### 表层：8-4 L-55 fail-fast 设计 print 到 stdout

```python
# skills/rss-intelligence/scripts/etf_real_time_fetcher.py:348 (v2.5)
except Exception as e:
    # v2.5 L-55: fail-fast 已生效，直接记录并降级到备用源
    print(f"⚠️ 东方财富 {index_code} fail-fast: {type(e).__name__}")
    eastmoney_fail_fast = True
```

### 深层：用户视角"持续报错" = stdout 噪声

- 文博每天看飞书推送/日报/日志 → 看到 `⚠️ ... fail-fast` → 误读为"持续报错"
- 实际是 **设计性健康探针**：东方财富 push2 API 100% 拒连（8-4 起），立即 fail 不 retry 节省 54 秒
- 探针 print 到 stdout 是 8-4 L-55 的设计 — 但**没让文博理解这是探针不是错**
- 数据 100% 正常（腾讯 qt.gtimg.cn 兜底成功）

---

## 修复（8-17 L-61 · v2.7）

### 改动文件

`skills/rss-intelligence/scripts/etf_real_time_fetcher.py`（27159B → 27129B，-30B）

### 改动 2 处

| 位置 | 改动前 | 改动后 |
|:---|:---|:---|
| **行 257**（ETF 实时行情）| `print(f"⚠️ ETF {etf_code} 东方财富 fail-fast: {type(e).__name__}")` | `pass`（注释保留 L-55 设计意图 + L-61 决策留痕）|
| **行 348**（指数估值）| `print(f"⚠️ 东方财富 {index_code} fail-fast: {type(e).__name__}")` | 删除（同上）|

### 注释留痕（设计意图不能丢）

```python
# v2.5 L-55: fail-fast 路径（v2.7 8-17 L-61: print 已删，避免 stdout 误读为"持续报错"）
pass

# v2.5 L-55: fail-fast 已生效，直接降级到备用源（v2.7 8-17 L-61: print 已删，避免 stdout 误读）
eastmoney_fail_fast = True
```

### 备份文件

`skills/rss-intelligence/scripts/etf_real_time_fetcher.py.bak.20260817-l61-a1`（27159B）

---

## 端到端验证（L-15 6 步走完）

| 步骤 | 验证项 | 结果 |
|:---:|:---|:---|
| 1 | 语法检查 `python3 -m py_compile` | ✅ 编译通过 |
| 2 | 单测 4 个宽基指数 `000016/000300/000905/000688` | ✅ 4/4 数据拿到 |
| 3 | **STDOUT 无 fail-fast** | ✅ 0 次出现"东方财富 fail-fast" |
| 4 | 数据正确（real data）| ✅ 2916.13 / 4665.88 / 7990.33 / 1717.68 |
| 5 | 异常路径有 raise（fallback 仍触发）| ✅ 走腾讯 qt.gtimg.cn 兜底 |
| 6 | 写 INC + lessons | ✅ 本文 + L-61 lesson |

### 4 个宽基实测数据（09:23 CST）

```
000016: point=2916.13 source=腾讯备用源(8-4 L-55) + 预设估值
000300: point=4665.88 source=腾讯备用源(8-4 L-55) + 预设估值
000905: point=7990.33 source=腾讯备用源(8-4 L-55) + 预设估值
000688: point=1717.68 source=腾讯备用源(8-4 L-55) + 预设估值

STDOUT 计数:
⚠️ 东方财富 fail-fast 出现次数: 0   ✅
✅ 腾讯备用源 出现次数: 8
```

---

## L-61 族首 4 子教训

| # | 教训 | 防错场景 |
|:---:|:---|:---|
| **L-61.1** | 设计性 print 必须明确标注意图（探针 vs 错误）| 文博 3 次问同样问题 = 探针被误读为错误 |
| **L-61.2** | 健康探针优先 `logging.debug` 而非 stdout | stdout = 用户视角噪声源 |
| **L-61.3** | 用户视角"持续报错" = stdout 噪声 = 必须消除 | 设计意图 ≠ 用户体验 |
| **L-61.4** | 同一报错问 N 次 = 沟通失败 ≠ 技术失败 | L-29 教训 — 必须先解决"让用户理解" |

---

## 边界守住 7 项

| 边界 | 实证 |
|:---|:---|
| **C-1 闭环** | 3 件 write 全部成功（INC + lesson + registry）|
| **C-2 分段** | 3 个文件独立写 |
| **L-15 端到端** | 6 步全过 + 4 个宽基 dry-run |
| **L-17 read 3 行** | `etf_real_time_fetcher.py` 256-260 + 344-352 已 grep |
| **L-31 路径守** | INC/lesson 都在 `review-logs/` 子目录 ✅ |
| **L-34 cron argv** | 不需要改 cron argv（cron 指向 `etf_hegang_report.py`，不是 fetcher；改 fetcher 内部 print 3 上游受益）|
| **L-49.10 等拍板** | 09:08 接单 → 09:14 给 3 选项 → 09:19 文博选 A → 才动手 |

---

## 验证窗口（8-17 → 8-24）

| 节点 | 期望 | 状态 |
|:---|:---|:---:|
| **8-17 09:25** | INC + L-61 + 改 + 验证闭环 | ✅ |
| **8-18 08:35** | `etf.hegang.report` cron 跑通（无 fail-fast print）| ⏳ 23h 后 |
| **8-19 21:00** | C-3 cron 自检（日报"东方财富 fail-fast"频次 = 0）| ⏳ 2d 后 |
| **8-24 周日 22:00** | cron_argv_watchdog 跑（含路径一致性）| ⏳ 7d 后 |

---

## 待办（边界守）

- [ ] 8-18 08:35 cron 跑通后看飞书推送是否还有 fail-fast 字样
- [ ] 9-11 30 天后看 fail-fast 是否被完全遗忘（无新增复盘）
- [ ] L-61.2 logging.debug 改造（如未来想恢复探针能力）

---

*🕵️ 尼克·弗瑞 · 2026-08-17 09:25 CST · INC-2026-08-17-001 闭环 · L-61 族首 · 17 min 闭环 · fail-fast print 治理 · 4 子教训治本循环已启动*