---
title: GITHUB GROWTH SCAN 2026-12-26
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-26
---


# GitHub 增长扫描报告（2026-12-26）


> **生成时间**：2026-12-26 01:35 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 256 |
| 有效候选（去噪后）| 256 |

| 命中增长阈值 | 22 |
| 本次自动订阅 | **17** |

| 现有订阅总数 | 155 → 172 |

| 基线快照仓库数 | 338 → 341 |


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

| [l0ng-ai/openidea](https://github.com/l0ng-ai/openidea) | **264.0** | 17,158 | 65天 | TypeScript | 🤖 Agent 264.0/天 | Open-source IDE with a workspace for running coding agents in parallel. Code intelligence, |



### 📊 Data Agent（7）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [Carm1ne6/quant-strategies](https://github.com/Carm1ne6/quant-strategies) | **34.6** | 484 | 14天 | Python | 📊 Data Agent 34.6/天 | The quant playbook your AI runs: a GPT-6.3 Astra agent that works the desk alone, 14 strat |

| [liujh0729-jpg/AI-enterprise-OEM](https://github.com/liujh0729-jpg/AI-enterprise-OEM) | **27.0** | 603 | 52天 | TypeScript | 📊 Data Agent 27.0/天 | 项目简介：AI企业服务，包括Agent、营销、内容创作、CRM、OA、BI、RPA、邮箱、OKR等，支持财税、供销网络、法律服务、智库、物流、灵活用工、跨境出海等。支持SNS商务人 |

| [rootSunc/CNEquity](https://github.com/rootSunc/CNEquity) | **12.0** | 1,243 | 180天 | Python | 📊 Data Agent 12.0/天 | 开源中国股市（A股）本地数据湖：沪深股票行情、A股股票数据与金融数据，面向量化研究、量化交易与回测，含财务数据、期货数据、资金流向、公告、指数行业与宏观。86个日更数据集，复权与历 |

| [zzhahn/a_stock_level2_data](https://github.com/zzhahn/a_stock_level2_data) | **12.0** | 509 | 88天 | — | 📊 Data Agent 12.0/天 | A股level2行情数据接口 level2行情 level2数据 level2接口 level2实时行情 L2实时行情 level2实时 L2实时 实时level2 实时L2 实时 |

| [AmphionTeam/AmphionLive](https://github.com/AmphionTeam/AmphionLive) | **11.9** | 511 | 43天 | Python | 📊 Data Agent 11.9/天 | AmphionLive: An open-source full-duplex voice interaction agent. Open models, data, and ha |

| [franzenzenhofer/big-arrow-on-the-screen](https://github.com/franzenzenhofer/big-arrow-on-the-screen) | **11.5** | 899 | 78天 | Swift | 📊 Data Agent 11.5/天 | Let your AI agents paint big arrows, boxes and text on your Mac screen. One CLI, click-thr |

| [ray-r-ren/agent-apprenticeship](https://github.com/ray-r-ren/agent-apprenticeship) | **8.3** | 1,564 | 189天 | Python | 📊 Data Agent 8.3/天 | The living ecosystem where AI agents complete tasks through workflow loops, improve throug |



### 🧑‍💼 Personal Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [Mariowatson09/marvin-ai](https://github.com/Mariowatson09/marvin-ai) | **130.5** | 261 | 2天 | Rust | 🧑‍💼 Personal Agent 130.5/天 | For developers and IT teams automating desktop workflows, Marvin AI is the Windows assista |

| [Straniero44/wenai](https://github.com/Straniero44/wenai) | **17.0** | 975 | 122天 | Python | 🧑‍💼 Personal Agent 17.0/天 | An intimate AI companion skill for OpenClaw (compatible with similar Agent frameworks) — f |

| [qybaihe/botark](https://github.com/qybaihe/botark) | **14.0** | 448 | 52天 | TypeScript | 🧑‍💼 Personal Agent 14.0/天 | All your personal AI agents (Grok Bot, ChatGPT Dot, Meta Muse, Hark & Hermes) in one nativ |

| [agentverse-os/AgentVerse-OS](https://github.com/agentverse-os/AgentVerse-OS) | **13.7** | 1,407 | 103天 | Rust | 🧑‍💼 Personal Agent 13.7/天 | Personal cloud OS for a developer and their AI agents on a single server. One-command inst |

| [hardenrun/aif](https://github.com/hardenrun/aif) | **13.5** | 1,966 | 146天 | — | 🧑‍💼 Personal Agent 13.5/天 | On device Firewall for Coding and Personal Agents |

| [BotHarness/DeepSeekBot](https://github.com/BotHarness/DeepSeekBot) | **11.5** | 1,134 | 99天 | TypeScript | 🧑‍💼 Personal Agent 11.5/天 | Open-source GrokBot alternative built on DeepSeek Harness. Build your personal bot team: m |

| [chenkezhen480/dsh-world](https://github.com/chenkezhen480/dsh-world) | **11.2** | 692 | 62天 | TypeScript | 🧑‍💼 Personal Agent 11.2/天 | 给TA一个完整的世界（基于液态神经网络的自演化情绪，自唤醒的主动世界线，记忆架构，配套的压缩策略，人设卡，多对外渠道，多世界实例运转等多项能力）将你的dsh改造为面向个人陪伴场景下 |

| [Chisiki1/muse-agent-operations-kit](https://github.com/Chisiki1/muse-agent-operations-kit) | **11.0** | 485 | 44天 | Python | 🧑‍💼 Personal Agent 11.0/天 | An adoption kit for operating a personal AI agent (Muse) over time: a self-improvement loo |



### 📚 学习手册 / Handbook（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [amitshekhariitbhu/ai-system-design](https://github.com/amitshekhariitbhu/ai-system-design) | **13.7** | 1,249 | 91天 | Markdown | 📚 学习手册 / Handbook 13.7/天 | AI System Design - Learn how to design AI systems built on LLMs, RAG, and AI Agents step b |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 4348.1 | — | 4348.1 | 962.9 | 43,481 | agent | ✅ |

| [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go) | 2194.7 | — | 1266.5 | 2194.7 | 77,255 | agent | ✅ |

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 1735.5 | — | 1735.5 | 759.9 | 38,180 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1120.5 | — | 1120.5 | 402.9 | 219,618 | agent | ✅ |

| [Ebony-Vinyl/dsh-our-free-model](https://github.com/Ebony-Vinyl/dsh-our-free-model) | 1106.6 | — | 1106.6 | 263.0 | 101,809 | agent | ✅ |

| [PopostAI/popost](https://github.com/PopostAI/popost) | 617.9 | — | 307.9 | 617.9 | 11,084 | agent | ✅ |

| [PycKamil/skyfall](https://github.com/PycKamil/skyfall) | 574.0 | — | 574.0 | 334.0 | 2,870 | data_agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 561.8 | — | 561.8 | 317.0 | 52,252 | agent | ✅ |

| [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | 549.9 | — | 146.6 | 549.9 | 12,750 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 474.8 | — | 474.8 | 177.0 | 90,209 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 468.5 | — | 468.5 | 28.0 | 25,768 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 424.3 | — | 424.3 | 101.0 | 33,095 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 416.8 | — | 416.8 | 88.0 | 21,672 | agent | ✅ |

| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 384.9 | — | 384.9 | 114.0 | 14,627 | agent | ✅ |

| [doorlessai/stickman-video-director](https://github.com/doorlessai/stickman-video-director) | 380.9 | — | 97.0 | 380.9 | 13,975 | agent | ✅ |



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
