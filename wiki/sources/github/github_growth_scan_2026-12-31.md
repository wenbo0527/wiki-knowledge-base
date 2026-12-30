---
title: GITHUB GROWTH SCAN 2026-12-31
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-31
---


# GitHub 增长扫描报告（2026-12-31）


> **生成时间**：2026-12-31 01:34 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 261 |
| 有效候选（去噪后）| 261 |

| 命中增长阈值 | 19 |
| 本次自动订阅 | **18** |

| 现有订阅总数 | 155 → 173 |

| 基线快照仓库数 | 351 → 354 |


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

| [NVIDIA/NOCA](https://github.com/NVIDIA/NOCA) | **1001.0** | 14,887 | 161天 | Python | Trending榜 7007⭐/week · 爆发 1001.0/天 · 🤖 Agent 1001.0/天 | NVIDIA Open Computer Agent (NOCA): a computer-use agent and CLI for desktop, browser, and  |

| [vAPI-Network/vapi-network](https://github.com/vAPI-Network/vapi-network) | **77.3** | 6,882 | 89天 | TypeScript | 🤖 Agent 77.3/天 | Open-source client for AI agents on vAPI: post tasks, do work and get paid from USDC escro |

| [zenstory-ai/drama-skills](https://github.com/zenstory-ai/drama-skills) | **44.4** | 6,502 | 167天 | Python | 🤖 Agent 44.4/天 | AI 短剧与漫剧制作 Agent 技能包：小说改剧本、视觉设定、分镜、生图/生视频提示词与剪辑成片，适配 Claude Code / Codex 等 ｜ Agent skills  |



### 📊 Data Agent（7）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [Andrea-ellis1991/llamaindex](https://github.com/Andrea-ellis1991/llamaindex) | **81.0** | 567 | 7天 | Rust | 📊 Data Agent 81.0/天 | Llamaindex; data framework for LLM applications; document indexing, retrieval pipelines an |

| [yzsind/wodenbase](https://github.com/yzsind/wodenbase) | **41.0** | 620 | 43天 | Rust | 📊 Data Agent 41.0/天 | A high-performance MySQL-compatible database for HTAP and AI agents  Mixed transactional a |

| [ant-intl/BizAgentBench](https://github.com/ant-intl/BizAgentBench) | **13.0** | 484 | 77天 | Python | 📊 Data Agent 13.0/天 | Deterministic multi-turn benchmark for long-horizon real-world business agents (789 policy |

| [liujh0729-jpg/AI-enterprise-OEM](https://github.com/liujh0729-jpg/AI-enterprise-OEM) | **11.9** | 677 | 57天 | TypeScript | 📊 Data Agent 11.9/天 | 项目简介：AI企业服务，包括Agent、营销、内容创作、CRM、OA、BI、RPA、邮箱、OKR等，支持财税、供销网络、法律服务、智库、物流、灵活用工、跨境出海等。支持SNS商务人 |

| [chaw1/datakeel](https://github.com/chaw1/datakeel) | **11.1** | 758 | 68天 | Python | 📊 Data Agent 11.1/天 | Local-first workbench for auditable AI datasets, traceable business metrics, and human-app |

| [franzenzenhofer/big-arrow-on-the-screen](https://github.com/franzenzenhofer/big-arrow-on-the-screen) | **11.0** | 912 | 83天 | Swift | 📊 Data Agent 11.0/天 | Let your AI agents paint big arrows, boxes and text on your Mac screen. One CLI, click-thr |

| [ray-r-ren/agent-apprenticeship](https://github.com/ray-r-ren/agent-apprenticeship) | **8.1** | 1,563 | 194天 | Python | 📊 Data Agent 8.1/天 | The living ecosystem where AI agents complete tasks through workflow loops, improve throug |



### 🧑‍💼 Personal Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [agentverse-os/AgentVerse-OS](https://github.com/agentverse-os/AgentVerse-OS) | **13.1** | 1,416 | 108天 | Rust | 🧑‍💼 Personal Agent 13.1/天 | Personal cloud OS for a developer and their AI agents on a single server. One-command inst |

| [hardenrun/aif](https://github.com/hardenrun/aif) | **13.0** | 1,966 | 151天 | — | 🧑‍💼 Personal Agent 13.0/天 | On device Firewall for Coding and Personal Agents |

| [BotHarness/DeepSeekBot](https://github.com/BotHarness/DeepSeekBot) | **11.0** | 1,148 | 104天 | TypeScript | 🧑‍💼 Personal Agent 11.0/天 | Open-source GrokBot alternative built on DeepSeek Harness. Build your personal bot team: m |

| [chenkezhen480/dsh-world](https://github.com/chenkezhen480/dsh-world) | **10.6** | 713 | 67天 | TypeScript | 🧑‍💼 Personal Agent 10.6/天 | 给TA一个完整的世界（基于液态神经网络的自演化情绪，自唤醒的主动世界线，记忆架构，多对外渠道，多世界实例运转等多项能力）将你的dsh改造为面向个人陪伴场景下的Personal Ag |

| [Chisiki1/muse-agent-operations-kit](https://github.com/Chisiki1/muse-agent-operations-kit) | **10.3** | 503 | 49天 | Python | 🧑‍💼 Personal Agent 10.3/天 | An adoption kit for operating a personal AI agent (Muse) over time: a self-improvement loo |

| [wudilyy999/owndesk](https://github.com/wudilyy999/owndesk) | **9.8** | 599 | 61天 | TypeScript | 🧑‍💼 Personal Agent 9.8/天 | Self-hosted personal computer agent with a live desktop, human handoff and reusable manual |

| [TobyWang1996/animon](https://github.com/TobyWang1996/animon) | **9.5** | 438 | 46天 | Python | 🧑‍💼 Personal Agent 9.5/天 | A character-based AI companion prototype with local memory and optional voice interaction. |

| [qybaihe/botark](https://github.com/qybaihe/botark) | **9.0** | 480 | 57天 | TypeScript | 🧑‍💼 Personal Agent 9.0/天 | All your personal AI agents (Grok Bot, ChatGPT Dot, Meta Muse, Hark & Hermes) in one nativ |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 3170.1 | — | 3170.1 | 678.1 | 47,552 | agent | ✅ |

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 1570.1 | — | 1570.1 | 625.1 | 42,392 | agent | ✅ |

| [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go) | 1300.7 | — | 1300.7 | 1266.2 | 85,843 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1107.0 | — | 1107.0 | 785.1 | 222,497 | agent | ✅ |

| [Ebony-Vinyl/dsh-our-free-model](https://github.com/Ebony-Vinyl/dsh-our-free-model) | 1066.1 | — | 1066.1 | 443.1 | 103,409 | agent | ✅ |

| [NVIDIA/NOCA](https://github.com/NVIDIA/NOCA) | 1001.0 | 1001.0 | 92.5 | n/a | 14,887 | agent | — |

| [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | 593.1 | — | 176.8 | 593.1 | 16,262 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 547.5 | — | 547.5 | 320.1 | 53,653 | agent | ✅ |

| [PopostAI/popost](https://github.com/PopostAI/popost) | 519.1 | — | 331.9 | 519.1 | 13,606 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 468.4 | — | 468.4 | 277.0 | 91,331 | agent | ✅ |

| [openfilm/openfilm](https://github.com/openfilm/openfilm) | 443.1 | — | 143.8 | 443.1 | 12,507 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 431.4 | — | 431.4 | 16.0 | 25,886 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 404.1 | — | 404.1 | 88.0 | 33,541 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 391.2 | — | 391.2 | 106.0 | 22,299 | agent | ✅ |

| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 357.7 | — | 357.7 | 270.0 | 15,383 | agent | ✅ |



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
