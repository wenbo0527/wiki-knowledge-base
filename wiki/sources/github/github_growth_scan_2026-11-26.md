---
title: GITHUB GROWTH SCAN 2026-11-26
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-11-26
---


# GitHub 增长扫描报告（2026-11-26）


> **生成时间**：2026-11-26 01:33 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 238 |
| 有效候选（去噪后）| 237 |

| 命中增长阈值 | 3 |
| 本次自动订阅 | **3** |

| 现有订阅总数 | 155 → 158 |

| 基线快照仓库数 | 257 → 261 |


## 二、各分类阈值

| 分类 | 最低 ⭐/天 | 最低总 stars | 单次上限 |
|:---|---:|---:|---:|

| 🤖 Agent | 25.0 | 500 | 8 |

| 📊 Data Agent | 8.0 | 200 | 8 |

| 🧑‍💼 Personal Agent | 8.0 | 200 | 8 |

| 📚 学习手册 / Handbook | 12.0 | 300 | 8 |

| 🔥 通用爆发线 | 300.0 | — | — |


## 三、本次命中（自动订阅）


### 🤖 Agent（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [nightly-labs/openbot](https://github.com/nightly-labs/openbot) | **103.3** | 10,744 | 104天 | TypeScript | 🤖 Agent 103.3/天 | A local-first desktop workspace for persistent AI teammates. Run Codex, Claude, and Grok w |



### 📊 Data Agent（2）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [DevnorsAI/devnors-data-python](https://github.com/DevnorsAI/devnors-data-python) | **10.0** | 897 | 124天 | Python | 📊 Data Agent 10.0/天 | Devnors Data - Python SDK: 接口,数据API,裁判文书,Legal Case,法律法规,法条,Law Article,企业工商,Company Regis |

| [zzhahn/a_stock_level2_data](https://github.com/zzhahn/a_stock_level2_data) | **8.0** | 362 | 58天 | — | 📊 Data Agent 8.0/天 | A股level2行情数据接口 level2行情 level2数据 level2接口 level2实时行情 L2实时行情 level2实时 L2实时 实时level2 实时L2 实时 |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1196.3 | — | 1196.3 | 642.1 | 198,585 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 982.8 | — | 982.8 | 110.0 | 24,570 | agent | ✅ |

| [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) | 713.1 | — | 36.9 | 713.1 | 6,344 | agent/data_agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 657.6 | — | 657.6 | 453.1 | 41,430 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 607.9 | — | 607.9 | 162.0 | 29,179 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 563.1 | — | 318.0 | 563.1 | 12,403 | agent/handbook | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 536.0 | — | 536.0 | 227.0 | 11,791 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 489.1 | — | 489.1 | 414.0 | 78,257 | agent | ✅ |

| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 435.1 | — | 132.6 | 435.1 | 11,002 | agent | ✅ |

| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | 394.0 | — | 72.1 | 394.0 | 11,105 | agent/handbook | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 378.0 | — | 314.5 | 378.0 | 22,961 | agent | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 358.6 | — | 358.6 | 18.0 | 24,741 | agent | ✅ |

| [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) | 327.0 | — | 126.2 | 327.0 | 9,209 | agent | ✅ |

| [simplexai-labs/linger](https://github.com/simplexai-labs/linger) | 308.3 | — | 308.3 | 291.0 | 4,624 | personal_agent | ✅ |

| [kaomei/stickman-video-director](https://github.com/kaomei/stickman-video-director) | 276.0 | — | 72.7 | 276.0 | 8,287 | agent | ✅ |



## 五、维护


```bash
python3 scripts/github_growth_scanner.py            # 全量扫描 + 自动订阅

python3 scripts/github_growth_scanner.py --dry-run  # 预演，不订阅
```


- 基线快照：`data/github_growth_baseline.json`（轨道B 差分的基线）

- 首次发现台账：`data/github_growth_seen.json`

- 自动订阅写回：`scripts/github_tracked_repos.json`（tier=`growth`），**每次写入前自动备份**

- 阈值调整：改脚本顶部 `CATEGORIES` 的 `min_velocity` / `min_stars`

---


*尼克·弗瑞 · 自动生成 · github_growth_scanner.py*
