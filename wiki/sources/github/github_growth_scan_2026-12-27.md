---
title: GITHUB GROWTH SCAN 2026-12-27
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-27
---


# GitHub 增长扫描报告（2026-12-27）


> **生成时间**：2026-12-27 01:35 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 258 |
| 有效候选（去噪后）| 258 |

| 命中增长阈值 | 17 |
| 本次自动订阅 | **15** |

| 现有订阅总数 | 155 → 170 |

| 基线快照仓库数 | 341 → 344 |


## 二、各分类阈值

| 分类 | 最低 ⭐/天 | 最低总 stars | 单次上限 |
|:---|---:|---:|---:|

| 🤖 Agent | 25.0 | 500 | 8 |

| 📊 Data Agent | 8.0 | 200 | 8 |

| 🧑‍💼 Personal Agent | 8.0 | 200 | 8 |

| 📚 学习手册 / Handbook | 12.0 | 300 | 8 |

| 🔥 通用爆发线 | 300.0 | — | — |


## 三、本次命中（自动订阅）


### 📊 Data Agent（6）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [agentscope-ai/QwenPaw-Data](https://github.com/agentscope-ai/QwenPaw-Data) | **15.0** | 406 | 166天 | Python | 📊 Data Agent 15.0/天 | Agentic enterprise data analytics: semantic grounding (DataBridge), reusable methods (Skil |

| [chaw1/datakeel](https://github.com/chaw1/datakeel) | **11.8** | 757 | 64天 | Python | 📊 Data Agent 11.8/天 | Local-first workbench for auditable AI datasets, traceable business metrics, and human-app |

| [AmphionTeam/AmphionLive](https://github.com/AmphionTeam/AmphionLive) | **11.8** | 521 | 44天 | Python | 📊 Data Agent 11.8/天 | AmphionLive: An open-source full-duplex voice interaction agent. Open models, data, and ha |

| [franzenzenhofer/big-arrow-on-the-screen](https://github.com/franzenzenhofer/big-arrow-on-the-screen) | **11.4** | 899 | 79天 | Swift | 📊 Data Agent 11.4/天 | Let your AI agents paint big arrows, boxes and text on your Mac screen. One CLI, click-thr |

| [rootSunc/CNEquity](https://github.com/rootSunc/CNEquity) | **11.0** | 1,254 | 181天 | Python | 📊 Data Agent 11.0/天 | 开源中国股市（A股）本地数据湖：沪深股票行情、A股股票数据与金融数据，面向量化研究、量化交易与回测，含财务数据、期货数据、资金流向、公告、指数行业与宏观。86个日更数据集，复权与历 |

| [ray-r-ren/agent-apprenticeship](https://github.com/ray-r-ren/agent-apprenticeship) | **8.2** | 1,565 | 190天 | Python | 📊 Data Agent 8.2/天 | The living ecosystem where AI agents complete tasks through workflow loops, improve throug |



### 🧑‍💼 Personal Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [agentverse-os/AgentVerse-OS](https://github.com/agentverse-os/AgentVerse-OS) | **13.5** | 1,409 | 104天 | Rust | 🧑‍💼 Personal Agent 13.5/天 | Personal cloud OS for a developer and their AI agents on a single server. One-command inst |

| [hardenrun/aif](https://github.com/hardenrun/aif) | **13.4** | 1,966 | 147天 | — | 🧑‍💼 Personal Agent 13.4/天 | On device Firewall for Coding and Personal Agents |

| [BotHarness/DeepSeekBot](https://github.com/BotHarness/DeepSeekBot) | **11.4** | 1,137 | 100天 | TypeScript | 🧑‍💼 Personal Agent 11.4/天 | Open-source GrokBot alternative built on DeepSeek Harness. Build your personal bot team: m |

| [chenkezhen480/dsh-world](https://github.com/chenkezhen480/dsh-world) | **11.0** | 696 | 63天 | TypeScript | 🧑‍💼 Personal Agent 11.0/天 | 给TA一个完整的世界（基于液态神经网络的自演化情绪，自唤醒的主动世界线，记忆架构，配套的压缩策略，人设卡，多对外渠道，多世界实例运转等多项能力）将你的dsh改造为面向个人陪伴场景下 |

| [Chisiki1/muse-agent-operations-kit](https://github.com/Chisiki1/muse-agent-operations-kit) | **10.9** | 491 | 45天 | Python | 🧑‍💼 Personal Agent 10.9/天 | An adoption kit for operating a personal AI agent (Muse) over time: a self-improvement loo |

| [wudilyy999/owndesk](https://github.com/wudilyy999/owndesk) | **10.4** | 593 | 57天 | TypeScript | 🧑‍💼 Personal Agent 10.4/天 | Self-hosted personal computer agent with a live desktop, human handoff and reusable manual |

| [TobyWang1996/animon](https://github.com/TobyWang1996/animon) | **9.6** | 404 | 42天 | Python | 🧑‍💼 Personal Agent 9.6/天 | A character-based AI companion prototype with local memory and optional voice interaction. |

| [composio-community/open-dot](https://github.com/composio-community/open-dot) | **8.5** | 745 | 88天 | TypeScript | 🧑‍💼 Personal Agent 8.5/天 | Open-source personal AI agents that work on their own, on their own computers. Mac app, Op |



### 📚 学习手册 / Handbook（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [amitshekhariitbhu/ai-system-design](https://github.com/amitshekhariitbhu/ai-system-design) | **13.6** | 1,253 | 92天 | Markdown | 📚 学习手册 / Handbook 13.6/天 | AI System Design - Learn how to design AI systems built on LLMs, RAG, and AI Agents step b |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 4024.5 | — | 4024.5 | 788.0 | 44,269 | agent | ✅ |

| [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go) | 2403.1 | — | 1284.8 | 2403.1 | 79,658 | agent | ✅ |

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 1708.8 | — | 1708.8 | 1122.1 | 39,302 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1116.8 | — | 1116.8 | 383.0 | 220,001 | agent | ✅ |

| [Ebony-Vinyl/dsh-our-free-model](https://github.com/Ebony-Vinyl/dsh-our-free-model) | 1098.1 | — | 1098.1 | 315.0 | 102,124 | agent | ✅ |

| [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | 793.0 | — | 153.9 | 793.0 | 13,543 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 558.9 | — | 558.9 | 282.0 | 52,534 | agent | ✅ |

| [PopostAI/popost](https://github.com/PopostAI/popost) | 554.0 | — | 314.5 | 554.0 | 11,638 | agent | ✅ |

| [PycKamil/skyfall](https://github.com/PycKamil/skyfall) | 508.0 | — | 508.0 | 178.0 | 3,048 | data_agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 473.1 | — | 473.1 | 157.0 | 90,366 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 460.5 | — | 460.5 | 20.0 | 25,788 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 420.0 | — | 420.0 | 82.0 | 33,177 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 410.2 | — | 410.2 | 68.0 | 21,740 | agent | ✅ |

| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 379.1 | — | 379.1 | 159.0 | 14,786 | agent | ✅ |

| [doorlessai/stickman-video-director](https://github.com/doorlessai/stickman-video-director) | 298.0 | — | 98.4 | 298.0 | 14,273 | agent | ✅ |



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
