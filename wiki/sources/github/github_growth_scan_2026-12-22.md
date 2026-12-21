---
title: GITHUB GROWTH SCAN 2026-12-22
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-22
---


# GitHub 增长扫描报告（2026-12-22）


> **生成时间**：2026-12-22 01:35 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 253 |
| 有效候选（去噪后）| 253 |

| 命中增长阈值 | 18 |
| 本次自动订阅 | **17** |

| 现有订阅总数 | 155 → 172 |

| 基线快照仓库数 | 324 → 328 |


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

| [PopostAI/popost](https://github.com/PopostAI/popost) | **248.9** | 7,965 | 32天 | TypeScript | 🤖 Agent 248.9/天 | Remake viral videos and image posts with AI agents. Turn links from 10+ platforms, includi |

| [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | **101.3** | 8,408 | 83天 | TypeScript | 🤖 Agent 101.3/天 | Cinematic launch films and motion design from code, directed by your coding agent. |

| [DevnorsAI/devnors-data-mcp](https://github.com/DevnorsAI/devnors-data-mcp) | **17.0** | 966 | 150天 | Python | 📊 Data Agent 17.0/天 | Devnors Data - MCP Server: MCP,Model Context Protocol,Claude,Cursor,WorkBuddy,接口,数据API,裁判文 |



### 📊 Data Agent（6）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [agentscope-ai/QwenPaw-Data](https://github.com/agentscope-ai/QwenPaw-Data) | **34.0** | 358 | 161天 | Python | 📊 Data Agent 34.0/天 | Agentic enterprise data analytics: semantic grounding (DataBridge), reusable methods (Skil |

| [gee-fox/geefox](https://github.com/gee-fox/geefox) | **28.2** | 593 | 21天 | Python | 📊 Data Agent 28.2/天 | GeeFox — An AI agent-powered, no-code visual web scraper that generates, fixes, and iterat |

| [DevnorsAI/devnors-data-mcp](https://github.com/DevnorsAI/devnors-data-mcp) | **17.0** | 966 | 150天 | Python | 📊 Data Agent 17.0/天 | Devnors Data - MCP Server: MCP,Model Context Protocol,Claude,Cursor,WorkBuddy,接口,数据API,裁判文 |

| [liujh0729-jpg/AI-enterprise-OEM](https://github.com/liujh0729-jpg/AI-enterprise-OEM) | **11.2** | 538 | 48天 | TypeScript | 📊 Data Agent 11.2/天 | 项目简介：AI企业服务，包括Agent、营销、内容创作、CRM、OA、BI、RPA、邮箱、OKR等，支持财税、供销网络、法律服务、智库、物流、灵活用工、跨境出海等。支持SNS商务人 |

| [zzhahn/a_stock_level2_data](https://github.com/zzhahn/a_stock_level2_data) | **11.0** | 480 | 84天 | — | 📊 Data Agent 11.0/天 | A股level2行情数据接口 level2行情 level2数据 level2接口 level2实时行情 L2实时行情 level2实时 L2实时 实时level2 实时L2 实时 |

| [ray-r-ren/agent-apprenticeship](https://github.com/ray-r-ren/agent-apprenticeship) | **8.5** | 1,564 | 185天 | Python | 📊 Data Agent 8.5/天 | The living ecosystem where AI agents complete tasks through workflow loops, improve throug |



### 🧑‍💼 Personal Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [JethroJames/awesome-robots-icl](https://github.com/JethroJames/awesome-robots-icl) | **18.0** | 234 | 109天 | Python | 🧑‍💼 Personal Agent 18.0/天 | Companion to “In-Context Learning for Robots: Foundations, Agentic Systems, and Self-Impro |

| [chenkezhen480/dsh-world](https://github.com/chenkezhen480/dsh-world) | **11.6** | 675 | 58天 | TypeScript | 🧑‍💼 Personal Agent 11.6/天 | 给TA一个完整的世界（基于液态神经网络的自演化情绪，自唤醒的主动世界线，记忆架构，配套的压缩策略，人设卡，多对外渠道，多世界实例运转等多项能力）将你的dsh改造为面向个人陪伴场景下 |

| [Chisiki1/muse-agent-operations-kit](https://github.com/Chisiki1/muse-agent-operations-kit) | **11.4** | 456 | 40天 | Python | 🧑‍💼 Personal Agent 11.4/天 | An adoption kit for operating a personal AI agent (Muse) over time: a self-improvement loo |

| [deemo0666/pallas-agent](https://github.com/deemo0666/pallas-agent) | **11.3** | 406 | 36天 | Swift | 🧑‍💼 Personal Agent 11.3/天 | Personal AI agent for iPhone, iPad & Mac — operates your signed-in apps without passwords, |

| [wudilyy999/owndesk](https://github.com/wudilyy999/owndesk) | **11.1** | 576 | 52天 | TypeScript | 🧑‍💼 Personal Agent 11.1/天 | Self-hosted personal computer agent with a live desktop, human handoff and reusable manual |

| [composio-community/open-dot](https://github.com/composio-community/open-dot) | **9.0** | 745 | 83天 | TypeScript | 🧑‍💼 Personal Agent 9.0/天 | Open-source personal AI agents that work on their own, on their own computers. Mac app, Op |

| [GHSaiMo/antigravity-mobile](https://github.com/GHSaiMo/antigravity-mobile) | **9.0** | 283 | 103天 | Go | 🧑‍💼 Personal Agent 9.0/天 | Multigravity — Open-source (MIT) native iOS & Android mobile companion for Google Antigrav |

| [Crokily/pi-durable-bot](https://github.com/Crokily/pi-durable-bot) | **8.9** | 481 | 54天 | TypeScript | 🧑‍💼 Personal Agent 8.9/天 | The open-source Grok Bot, without the app. The full personal agent, right inside the chat  |



### 📚 学习手册 / Handbook（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [bohr109/cs329z-learning-notes](https://github.com/bohr109/cs329z-learning-notes) | **74.0** | 781 | 87天 | JavaScript | 📚 学习手册 / Handbook 74.0/天 | Unofficial community study wiki for Stanford's CS 329Z: lecture guides, field notes, and s |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 6351.8 | — | 6351.8 | 2458.6 | 38,111 | agent | ✅ |

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 1947.5 | — | 1947.5 | 1212.3 | 35,055 | agent | ✅ |

| [Ebony-Vinyl/dsh-our-free-model](https://github.com/Ebony-Vinyl/dsh-our-free-model) | 1142.7 | — | 1142.7 | 307.8 | 100,555 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1133.7 | — | 1133.7 | 600.7 | 217,670 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 573.3 | — | 573.3 | 319.8 | 51,020 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 502.9 | — | 502.9 | 20.0 | 25,650 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 480.5 | — | 480.5 | 209.9 | 89,370 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 439.1 | — | 439.1 | 295.8 | 21,076 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 436.0 | — | 436.0 | 230.9 | 32,261 | agent | ✅ |

| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 412.3 | — | 412.3 | 199.9 | 14,017 | agent | ✅ |

| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | 319.8 | — | 92.7 | 319.8 | 14,460 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 288.3 | — | 288.3 | 118.9 | 18,739 | agent/handbook | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 281.0 | — | 281.0 | 81.0 | 27,819 | agent | ✅ |

| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 271.0 | — | 271.0 | 98.9 | 8,130 | agent | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 264.4 | — | 264.4 | 9.0 | 25,117 | agent | ✅ |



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
