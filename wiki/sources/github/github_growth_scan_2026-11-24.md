---
title: GITHUB GROWTH SCAN 2026-11-24
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-11-24
---


# GitHub 增长扫描报告（2026-11-24）


> **生成时间**：2026-11-24 01:34 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 235 |
| 有效候选（去噪后）| 233 |

| 命中增长阈值 | 7 |
| 本次自动订阅 | **7** |

| 现有订阅总数 | 151 → 158 |

| 基线快照仓库数 | 251 → 256 |


## 二、各分类阈值

| 分类 | 最低 ⭐/天 | 最低总 stars | 单次上限 |
|:---|---:|---:|---:|

| 🤖 Agent | 25.0 | 500 | 8 |

| 📊 Data Agent | 8.0 | 200 | 8 |

| 🧑‍💼 Personal Agent | 8.0 | 200 | 8 |

| 📚 学习手册 / Handbook | 12.0 | 300 | 8 |

| 🔥 通用爆发线 | 300.0 | — | — |


## 三、本次命中（自动订阅）


### 🤖 Agent（3）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) | **101.0** | 4,747 | 47天 | Python | 🤖 Agent 101.0/天 | Eleven free Claude skills that test a business before you launch it: a board trained on Ho |

| [everyinfra/everyinfra-agent-plugins](https://github.com/everyinfra/everyinfra-agent-plugins) | **47.0** | 744 | 82天 | Python | 🤖 Agent 47.0/天 · 📊 Data Agent 47.0/天 | EveryInfra MCP server & agent plugin: scraper API for TikTok, Instagram, Amazon, YouTube,  |

| [DevnorsAI/devnors-data-mcp](https://github.com/DevnorsAI/devnors-data-mcp) | **15.0** | 813 | 122天 | Python | 📊 Data Agent 15.0/天 | Devnors Data - MCP Server: MCP,Model Context Protocol,Claude,Cursor,WorkBuddy,接口,数据API,裁判文 |



### 📊 Data Agent（4）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [everyinfra/everyinfra-agent-plugins](https://github.com/everyinfra/everyinfra-agent-plugins) | **47.0** | 744 | 82天 | Python | 🤖 Agent 47.0/天 · 📊 Data Agent 47.0/天 | EveryInfra MCP server & agent plugin: scraper API for TikTok, Instagram, Amazon, YouTube,  |

| [DevnorsAI/devnors-data-mcp](https://github.com/DevnorsAI/devnors-data-mcp) | **15.0** | 813 | 122天 | Python | 📊 Data Agent 15.0/天 | Devnors Data - MCP Server: MCP,Model Context Protocol,Claude,Cursor,WorkBuddy,接口,数据API,裁判文 |

| [zzhahn/a_stock_level2_data](https://github.com/zzhahn/a_stock_level2_data) | **10.0** | 349 | 56天 | — | 📊 Data Agent 10.0/天 | A股level2行情数据接口 level2行情 level2数据 level2接口 level2实时行情 L2实时行情 level2实时 L2实时 实时level2 实时L2 实时 |

| [chaw1/datakeel](https://github.com/chaw1/datakeel) | **9.0** | 280 | 31天 | Python | 📊 Data Agent 9.0/天 | Local-first workbench for auditable AI datasets, traceable business metrics, and human-app |



### 🧑‍💼 Personal Agent（2）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [pdparchitect/noodle](https://github.com/pdparchitect/noodle) | **43.0** | 340 | 79天 | Swift | 🧑‍💼 Personal Agent 43.0/天 | Personal AI agents / grok bot alternative / muse alternative / dots alternative / duet alt |

| [coreyhaines31/makerskills](https://github.com/coreyhaines31/makerskills) | **10.0** | 944 | 172天 | Python | 🧑‍💼 Personal Agent 10.0/天 | AI agent skills for the personal operator's craft — decisions, research, second-brain, con |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1203.6 | — | 1203.6 | 625.8 | 197,393 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 1058.6 | — | 1058.6 | 128.0 | 24,347 | agent | ✅ |

| [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) | 898.7 | — | 27.7 | 898.7 | 4,715 | agent/data_agent | ✅ |

| [xerj-org/xerj](https://github.com/xerj-org/xerj) | 820.7 | — | 138.4 | 820.7 | 20,211 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 662.6 | — | 662.6 | 424.9 | 40,420 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 627.6 | — | 627.6 | 180.9 | 28,871 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 571.8 | — | 560.5 | 571.8 | 11,210 | agent | ✅ |

| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 527.8 | — | 125.0 | 527.8 | 10,127 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 490.2 | — | 490.2 | 460.8 | 77,444 | agent | ✅ |

| [ScrapeCreators/social-media-research-skills](https://github.com/ScrapeCreators/social-media-research-skills) | 401.9 | — | 43.7 | 401.9 | 7,386 | agent | ✅ |

| [simplexai-labs/linger](https://github.com/simplexai-labs/linger) | 378.9 | — | 318.2 | 378.9 | 4,137 | personal_agent | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 368.9 | — | 368.9 | 9.0 | 24,717 | agent | ✅ |

| [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) | 354.9 | — | 120.4 | 354.9 | 8,550 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 329.9 | — | 308.9 | 329.9 | 11,429 | agent/handbook | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 315.0 | — | 315.0 | 282.9 | 22,365 | agent | ✅ |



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
