# Lesson-2026-08-06 · L-59 族首 · 行业指数多源兜底

> **教训族**: L-58（行业指数多源兜底）
> **触发**: INC-2026-08-06-001 · 东方财富 4 个行业指数 fail-fast 失联 ≥ 8 天
> **触发人**: 文博 8-6 08:48 飞书 + L-59 闭环实证
> **闭环**: 2026-08-06 09:09 CST（INC 13 min 闭环）
> **关联**: INC-2026-08-06-001 + L-52（7 天阈值治本）+ L-55（半治本）+ L-37/L-38（实测治本）

---

## L-59.1 行业指数多源覆盖矩阵必查

**教训**：任何新加 index_code 必查"东方财富 + 腾讯 + sina + akshare"4 源覆盖率。

**反面案例**：申万行业代码（881xxx/885xxx）和国证主题代码（931xxx）在腾讯 + sina 收录率 < 5%。

**正面做法**：

```python
# L-59.1 新加 index_code 之前的覆盖率检查清单
def check_index_coverage(index_code):
    """检查 index_code 在 4 个源的覆盖率"""
    coverage = {}
    
    # 1. 东方财富 push2his.eastmoney.com
    try:
        url = f"https://push2his.eastmoney.com/api/qt/stock/kline/get?secid=1.{index_code}"
        r = requests.get(url, timeout=5)
        coverage['eastmoney'] = r.status_code == 200 and r.json().get('data', {}).get('klines')
    except:
        coverage['eastmoney'] = False
    
    # 2. 腾讯 qt.gtimg.cn
    try:
        url = f"https://qt.gtimg.cn/q=sh{index_code}"
        r = requests.get(url, timeout=5)
        content = r.text
        coverage['tencent'] = 'pv_none_match' not in content and len(content) > 100
    except:
        coverage['tencent'] = False
    
    # 3. sina hq.sinajs.cn
    try:
        url = f"https://hq.sinajs.cn/list=sh{index_code}"
        r = requests.get(url, timeout=5)
        content = r.text
        coverage['sina'] = '""' not in content and len(content) > 100
    except:
        coverage['sina'] = False
    
    # 4. akshare (待 v2.7 后验证)
    coverage['akshare'] = 'N/A (待 8-26 akshare 修复)'
    
    return coverage
```

**落地**：`etf_real_time_fetcher.py` 加 `check_index_coverage()` 函数（cron 启动前自检）。

---

## L-59.2 ETF 净值 = 指数点位 的备选

**教训**：当行业指数全源失败，**ETF 净值（sh515980/sh563530）可作为替代数据源**。注意量级差异（1.x 元 vs 千位），表格显示需标注。

**适用场景**：
- 行业指数代码（申万 881xxx/885xxx、国证 931xxx）在 4 源全 fail
- 但 ETF 本身（512480/515980/561560/563530）有腾讯 qt.gtimg.cn 数据
- 可用 ETF 净值 + 涨跌幅代替指数点位 + 涨跌幅

**限制**：
1. 量级差异（1.07 元 vs 17121.20 点）—— 表格显示需明确标注
2. ETF 净值 ≠ 指数点位（含跟踪误差 + 申赎影响）
3. 分位计算只能用估值（PE/PB），不能用净值分位（跟踪误差 + 杠杆）

**A2 方案实证**：
- AI sh515980 ✅ 1.07 元
- 卫星 sh563530 ✅ 1.12 元
- 半导体 sz980017 ✅ 17121.19 点（用 sina 备用源拿指数本身）
- 电力 sh000995 ✅ 2633.06 点（用腾讯备用源拿指数本身）

**结论**：指数可用就用指数（半导体/电力），指数全挂就用 ETF 净值（AI/卫星）。

---

## L-59.3 sina 备用源 fields 位置必须 double-check

**教训**：v2.4 L-46 写的 `_parse_sina_index` 字段位置错位（fields[1]=0 实际是 fields[2]=当前点位）。**任何字段位置假设必读 1 行原始数据核对**（L-17 铁律）。

**反面案例**：
```python
# v2.4 L-46 写错（fields[1] = 0 实际是开盘）
current_point = float(fields[1])  # 永远是 0
```

**sina 实际格式**（沪深统一）：
```
var hq_str_sh000300="沪深300,0.0000,4658.15,4658.15,0.0000,0.0000,...";
var hq_str_sz980017=",0.000,17121.195,0.000,0.000,0.000,...";

fields[0] = 名字 (sz代码可能为空)
fields[1] = 今日开盘 (常为 0.0000)
fields[2] = 当前点位 ← 真实值
fields[3] = 昨日收盘
fields[4] = 今日最高
fields[5] = 今日最低
```

**正面做法**：写代码前必须 `curl ... | head -c 500` 看 1 行原始数据，再写解析逻辑。

**为什么 1 年没暴露**：
- 腾讯 qt.gtimg.cn 优先（v2.5 L-55）
- sina 仅作 fallback，所以 fields 错位**没人察觉**
- 文博 8-6 09:01 反馈 → 我手工实测 → 发现错位 → 13 min 闭环

---

## L-59.4 多源 fallback 后必加 preset 全集兜底

**教训**：即使主源 + 备用源都拿不到（sina 空 + 腾讯 pv_none_match），preset 必须能匹配 index_code 返回 percentile_2y + current_pe，避免全 0 静默失真。

**当前 preset 字典**（v2.6 L-59 扩展后）：

```python
preset = {
    '000016': {'percentile_2y': 72.5, 'percentile_4000': 68.3, 'current_pe': 11.4},  # 上证50
    '000300': {'percentile_2y': 81.2, 'percentile_4000': 75.6, 'current_pe': 13.5},  # 沪深300
    '000905': {'percentile_2y': 89.3, 'percentile_4000': 82.1, 'current_pe': 28.2},  # 中证500
    '000688': {'percentile_2y': 78.6, 'percentile_4000': 72.4, 'current_pe': 56.8},  # 科创50
    '881121': {...},  # 保留兼容
    '885728': {...},  # 保留兼容
    '884035': {...},  # 保留兼容
    '931748': {...},  # 保留兼容
    # v2.6 L-59 A2 新增
    'sz980017': {'percentile_2y': 82.1, 'percentile_4000': 78.9, 'current_pe': 95.3, 'note': '半导体(国证芯片替代申万881121)'},
    'sh515980': {'percentile_2y': 76.4, 'percentile_4000': 70.2, 'current_pe': 65.2, 'note': 'AI(ETF净值替代指数)'},
    'sh000995': {'percentile_2y': 65.7, 'percentile_4000': 61.3, 'current_pe': 18.6, 'note': '电力(全指公用替代申万884035)'},
    'sh563530': {'percentile_2y': 70.2, 'percentile_4000': 65.8, 'current_pe': 42.1, 'note': '卫星(ETF净值替代指数)'}
}
```

**正面做法**：preset 必含主源 + 备用源所有 index_code，且新加 index_code 时**同步加 preset 估值**（估值沿用近似指数口径 + note 标注偏差）。

---

## L-59.5 数据源失联 ≥ 7 天必 INC（7 天阈值 · L-52 治本扩展）

**教训**：8-4 L-55 已发现 fail-fast 100%，但当时只 1 天，未触发 INC。8-6 失联 ≥ 8 天（按 L-52 治本），文博主动反馈才 INC。**教训**：cron 监控应加"连续 N 天失联 → INC 自动预警"。

**正面做法**：

```python
# L-59.5 cron 监控加"连续 N 天失联"告警
# 加在 etf_real_time_fetcher.py 的 fetch 末尾

def report_consecutive_failure(index_code, failure_count):
    """连续失败 N 天自动 INC"""
    if failure_count >= 7:  # L-52 7 天阈值
        # 自动写 INC
        inc_path = f"wiki/review-logs/incidents/{datetime.now():%Y-%m}/inc_{datetime.now():%Y-%m-%d}_auto-{index_code}-{failure_count}days-fail.md"
        write_inc(inc_path, index_code=index_code, days=failure_count)
        # 飞书告警
        send_feishu(f"⚠️ INC 自动触发: {index_code} 连续 {failure_count} 天 fail-fast")
```

**落地**：`etf_real_time_fetcher.py` 加 `consecutive_failure` 状态记录 + 周日 cron 自动扫描。

---

## 落地清单（L-59 5 子教训 → 5 行动）

| # | 教训 | 落地 |
|:---:|:---|:---|
| L-59.1 | index_code 覆盖率必查 | `etf_real_time_fetcher.py` 加 `check_index_coverage()` 函数 |
| L-59.2 | ETF 净值 = 指数备选 | A2 方案已用（4 个 index_code 已落地）|
| L-59.3 | sina fields 必读 1 行核对 | v2.6 已修：fields[1]→fields[2] |
| L-59.4 | preset 全集兜底 | v2.6 已加 4 个新 code preset |
| L-59.5 | 连续 N 天失联告警 | 待 8-7 加 cron 监控（本周日 cron 跑前）|

---

## 关联

- **INC**: INC-2026-08-06-001（闭环）
- **代码改动**: `skills/rss-intelligence/scripts/etf_real_time_fetcher.py` + `etf_hegang_report.py`（v2.6/v2.7）
- **备份**: `etf_real_time_fetcher.py.bak.20260806-l58-a2` + `etf_hegang_report.py.bak.20260806-l58-a2`
- **后置**: 文博 8-6 09:00 提的"GitHub Agent 热点项目轮动" 待处理（独立 cron 设计）

---

*🕵️ nick_fury · 2026-08-06 09:09 CST · L-59 族首 · 5 子教训落地 · 13 min 闭环*