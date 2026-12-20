---
title: GITHUB GROWTH SCAN 2026-12-21
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-21
---


# GitHub 增长扫描报告（2026-12-21）


> **生成时间**：2026-12-21 01:34 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 251 |
| 有效候选（去噪后）| 251 |

| 命中增长阈值 | 13 |
| 本次自动订阅 | **13** |

| 现有订阅总数 | 155 → 168 |

| 基线快照仓库数 | 321 → 324 |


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

| [rustyardorg/rustyard](https://github.com/rustyardorg/rustyard) | **140.3** | 842 | 6天 | Rust | 🤖 Agent 140.3/天 | Free, open-source app store and package manager for Rust apps. Includes an MCP server for  |

| [chen9965/shift](https://github.com/chen9965/shift) | **65.7** | 1,313 | 20天 | JavaScript | 🤖 Agent 65.7/天 | Open-source coding agent harness. Run competing patches in parallel, design tests independ |

| [igorsyrbu/openboard](https://github.com/igorsyrbu/openboard) | **51.7** | 827 | 16天 | Rust | 🤖 Agent 51.7/天 | A modern local-first project manager for Mac, Windows, and Linux, with a CLI and MCP serve |



### 📊 Data Agent（5）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [bitcloud-ai/Bittune](https://github.com/bitcloud-ai/Bittune) | **14.0** | 659 | 135天 | TypeScript | 📊 Data Agent 14.0/天 | Local-first engineering agent that deploys, benchmarks and tunes vLLM/SGLang inference ser |

| [DevnorsAI/devnors-data-python](https://github.com/DevnorsAI/devnors-data-python) | **11.0** | 1,040 | 149天 | Python | 📊 Data Agent 11.0/天 | Devnors Data - Python SDK: 接口,数据API,裁判文书,Legal Case,法律法规,法条,Law Article,企业工商,Company Regis |

| [zzhahn/a_stock_level2_data](https://github.com/zzhahn/a_stock_level2_data) | **10.0** | 469 | 83天 | — | 📊 Data Agent 10.0/天 | A股level2行情数据接口 level2行情 level2数据 level2接口 level2实时行情 L2实时行情 level2实时 L2实时 实时level2 实时L2 实时 |

| [ray-r-ren/agent-apprenticeship](https://github.com/ray-r-ren/agent-apprenticeship) | **8.5** | 1,564 | 184天 | Python | 📊 Data Agent 8.5/天 | The living ecosystem where AI agents complete tasks through workflow loops, improve throug |

| [agentscope-ai/QwenPaw-Data](https://github.com/agentscope-ai/QwenPaw-Data) | **8.0** | 324 | 160天 | Python | 📊 Data Agent 8.0/天 | Agentic enterprise data analytics: semantic grounding (DataBridge), reusable methods (Skil |



### 🧑‍💼 Personal Agent（5）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [qybaihe/botark](https://github.com/qybaihe/botark) | **16.0** | 394 | 47天 | TypeScript | 🧑‍💼 Personal Agent 16.0/天 | All your personal AI agents (Grok Bot, ChatGPT Dot, Meta Muse, Hark & Hermes) in one nativ |

| [TobyWang1996/animon](https://github.com/TobyWang1996/animon) | **12.0** | 347 | 36天 | Python | 🧑‍💼 Personal Agent 12.0/天 | A character-based AI companion prototype with local memory and optional voice interaction. |

| [composio-community/open-dot](https://github.com/composio-community/open-dot) | **9.1** | 745 | 82天 | TypeScript | 🧑‍💼 Personal Agent 9.1/天 | Open-source personal AI agents that work on their own, on their own computers. Mac app, Op |

| [Crokily/pi-durable-bot](https://github.com/Crokily/pi-durable-bot) | **9.1** | 480 | 53天 | TypeScript | 🧑‍💼 Personal Agent 9.1/天 | The open-source Grok Bot, without the app. The full personal agent, right inside the chat  |

| [2SinceJuly/SkyDot](https://github.com/2SinceJuly/SkyDot) | **9.1** | 365 | 40天 | TypeScript | 🧑‍💼 Personal Agent 9.1/天 | SkyDot: self-hosted personal AI assistant and team workbench |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 7130.2 | — | 7130.2 | 2468.0 | 35,651 | agent | ✅ |

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 1990.7 | — | 1990.7 | 870.3 | 33,842 | agent | ✅ |

| [Ebony-Vinyl/dsh-our-free-model](https://github.com/Ebony-Vinyl/dsh-our-free-model) | 1152.3 | — | 1152.3 | 319.1 | 100,247 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1136.5 | — | 1136.5 | 603.2 | 217,069 | agent | ✅ |

| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | 582.2 | — | 91.2 | 582.2 | 14,140 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 576.1 | — | 576.1 | 245.1 | 50,700 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 512.6 | — | 512.6 | 16.0 | 25,630 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 481.9 | — | 481.9 | 199.1 | 89,160 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 442.1 | — | 442.1 | 145.1 | 20,780 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 438.8 | — | 438.8 | 119.0 | 32,030 | agent | ✅ |

| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 418.7 | — | 418.7 | 210.1 | 13,817 | agent | ✅ |

| [xerj-org/xerj](https://github.com/xerj-org/xerj) | 297.1 | — | 161.1 | 297.1 | 27,870 | agent | ✅ |

| [nexu-io/opengame](https://github.com/nexu-io/opengame) | 292.8 | — | 292.8 | 61.0 | 7,320 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 290.9 | — | 290.9 | 106.0 | 18,620 | agent/handbook | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 283.0 | — | 283.0 | 105.0 | 27,738 | agent | ✅ |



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
