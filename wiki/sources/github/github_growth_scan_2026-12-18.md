---
title: GITHUB GROWTH SCAN 2026-12-18
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-18
---


# GitHub 增长扫描报告（2026-12-18）


> **生成时间**：2026-12-18 01:34 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 249 |
| 有效候选（去噪后）| 249 |

| 命中增长阈值 | 13 |
| 本次自动订阅 | **13** |

| 现有订阅总数 | 155 → 168 |

| 基线快照仓库数 | 314 → 316 |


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

| [StanislavV01/pdfctx](https://github.com/StanislavV01/pdfctx) | **36.5** | 729 | 20天 | Python | 🤖 Agent 36.5/天 | Document retrieval for AI agents (PDF, Word, PowerPoint, HTML). Same FinanceBench accuracy |



### 📊 Data Agent（3）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [yzsind/wodenbase](https://github.com/yzsind/wodenbase) | **15.3** | 459 | 30天 | Rust | 📊 Data Agent 15.3/天 | A high-performance MySQL-compatible database for HTAP and AI agents  Mixed transactional a |

| [ray-r-ren/agent-apprenticeship](https://github.com/ray-r-ren/agent-apprenticeship) | **8.6** | 1,565 | 181天 | Python | 📊 Data Agent 8.6/天 | The living ecosystem where AI agents complete tasks through workflow loops, improve throug |

| [zzhahn/a_stock_level2_data](https://github.com/zzhahn/a_stock_level2_data) | **8.0** | 476 | 80天 | — | 📊 Data Agent 8.0/天 | A股level2行情数据接口 level2行情 level2数据 level2接口 level2实时行情 L2实时行情 level2实时 L2实时 实时level2 实时L2 实时 |



### 🧑‍💼 Personal Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [wudilyy999/owndesk](https://github.com/wudilyy999/owndesk) | **11.7** | 561 | 48天 | TypeScript | 🧑‍💼 Personal Agent 11.7/天 | Self-hosted personal computer agent with a live desktop, human handoff and reusable manual |

| [TobyWang1996/animon](https://github.com/TobyWang1996/animon) | **10.2** | 337 | 33天 | Python | 🧑‍💼 Personal Agent 10.2/天 | A character-based AI companion prototype with local memory and optional voice interaction. |

| [deemo0666/pallas-agent](https://github.com/deemo0666/pallas-agent) | **9.9** | 318 | 32天 | Swift | 🧑‍💼 Personal Agent 9.9/天 | Personal AI agent for iPhone, iPad & Mac — operates your signed-in apps without passwords, |

| [2SinceJuly/SkyDot](https://github.com/2SinceJuly/SkyDot) | **9.9** | 365 | 37天 | TypeScript | 🧑‍💼 Personal Agent 9.9/天 | SkyDot: self-hosted personal AI assistant and team workbench |

| [composio-community/open-dot](https://github.com/composio-community/open-dot) | **9.4** | 745 | 79天 | TypeScript | 🧑‍💼 Personal Agent 9.4/天 | Open-source personal AI agents that work on their own, on their own computers. Mac app, Op |

| [Crokily/pi-durable-bot](https://github.com/Crokily/pi-durable-bot) | **9.4** | 468 | 50天 | TypeScript | 🧑‍💼 Personal Agent 9.4/天 | The open-source Grok Bot, without the app. The full personal agent, right inside the chat  |

| [pinganbbOvO/ai-companion-kit](https://github.com/pinganbbOvO/ai-companion-kit) | **8.3** | 579 | 70天 | JavaScript | 🧑‍💼 Personal Agent 8.3/天 | 给你的 AI 一副身体，和一点人味 —— 会记事、会看场合的 QQ 陪聊 + 能控制安卓手机的 MCP |

| [nikships/muse-cli](https://github.com/nikships/muse-cli) | **8.0** | 240 | 95天 | Python | 🧑‍💼 Personal Agent 8.0/天 | CLI for your personal muse.ai AI agent: chat, side chats, feed, goals, ideas, and sessions |



### 📚 学习手册 / Handbook（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [itsdecodingai/building-a-coding-agent-from-scratch-course](https://github.com/itsdecodingai/building-a-coding-agent-from-scratch-course) | **13.0** | 1,398 | 181天 | Python | 📚 学习手册 / Handbook 13.0/天 | Learn harness engineering by building Claude Code from scratch. Free, open-source course:  |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 12244.0 | — | 12244.0 | 8163.8 | 24,488 | agent | ✅ |

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 2219.3 | — | 2219.3 | 1389.1 | 31,070 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1144.9 | — | 1144.9 | 721.1 | 215,247 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 804.1 | — | 458.0 | 804.1 | 20,153 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 586.7 | — | 586.7 | 383.0 | 49,867 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 544.4 | — | 544.4 | 28.0 | 25,586 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 486.3 | — | 486.3 | 271.0 | 88,506 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 453.2 | — | 453.2 | 85.0 | 31,727 | agent | ✅ |

| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 430.5 | — | 430.5 | 382.0 | 12,914 | agent | ✅ |

| [Hithink-Tech-Org/Financial-API](https://github.com/Hithink-Tech-Org/Financial-API) | 406.0 | — | 35.7 | 406.0 | 6,819 | data_agent | ✅ |

| [dataelement/dsh-desktop](https://github.com/dataelement/dsh-desktop) | 335.0 | — | 163.7 | 335.0 | 20,626 | agent | ✅ |

| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | 329.0 | — | 91.4 | 329.0 | 16,090 | agent/handbook | ✅ |

| [nexu-io/opengame](https://github.com/nexu-io/opengame) | 323.1 | — | 323.1 | 61.0 | 7,109 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 299.8 | — | 299.8 | 111.0 | 18,290 | agent/handbook | ✅ |

| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 296.8 | — | 296.8 | 46.0 | 7,718 | agent | ✅ |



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
