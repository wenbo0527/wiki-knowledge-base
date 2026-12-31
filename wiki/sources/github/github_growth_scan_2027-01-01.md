---
title: GITHUB GROWTH SCAN 2027-01-01
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2027-01-01
---


# GitHub 增长扫描报告（2027-01-01）


> **生成时间**：2027-01-01 01:35 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 262 |
| 有效候选（去噪后）| 262 |

| 命中增长阈值 | 20 |
| 本次自动订阅 | **18** |

| 现有订阅总数 | 155 → 173 |

| 基线快照仓库数 | 354 → 357 |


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

| [DevnorsAI/devnors-data-mcp](https://github.com/DevnorsAI/devnors-data-mcp) | **19.0** | 1,047 | 160天 | Python | 📊 Data Agent 19.0/天 | MCP Server：让 AI Agent 用一个 API Key 调用中国数据——裁判文书检索、法律法规、企业工商信息查询与企业风险、海关编码（HS编码）、论文与专利检索、招投标 |



### 📊 Data Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [allenkhaled659/multi-on](https://github.com/allenkhaled659/multi-on) | **73.1** | 585 | 8天 | Rust | 📊 Data Agent 73.1/天 | Multi On is a browser automation tool that lets AI agents perform web tasks like form fill |

| [nabilfoster1/anchor-browser](https://github.com/nabilfoster1/anchor-browser) | **72.6** | 581 | 8天 | Rust | 📊 Data Agent 72.6/天 | Anchor Browser is a cloud browser that gives AI agents controlled access to web pages for  |

| [openbin-ai/binny](https://github.com/openbin-ai/binny) | **70.0** | 340 | 82天 | Go | 📊 Data Agent 70.0/天 | BINNY: an open source agent harness for reverse engineering. Plug in any model, or a local |

| [agentscope-ai/QwenPaw-Data](https://github.com/agentscope-ai/QwenPaw-Data) | **24.0** | 447 | 171天 | Python | 📊 Data Agent 24.0/天 | Agentic enterprise data analytics: semantic grounding (DataBridge), reusable methods (Skil |

| [DevnorsAI/devnors-data-mcp](https://github.com/DevnorsAI/devnors-data-mcp) | **19.0** | 1,047 | 160天 | Python | 📊 Data Agent 19.0/天 | MCP Server：让 AI Agent 用一个 API Key 调用中国数据——裁判文书检索、法律法规、企业工商信息查询与企业风险、海关编码（HS编码）、论文与专利检索、招投标 |

| [liujh0729-jpg/AI-enterprise-OEM](https://github.com/liujh0729-jpg/AI-enterprise-OEM) | **11.7** | 677 | 58天 | TypeScript | 📊 Data Agent 11.7/天 | 项目简介：AI企业服务，包括Agent、营销、内容创作、CRM、OA、BI、RPA、邮箱、OKR等，支持财税、供销网络、法律服务、智库、物流、灵活用工、跨境出海等。支持SNS商务人 |

| [chaw1/datakeel](https://github.com/chaw1/datakeel) | **11.0** | 758 | 69天 | Python | 📊 Data Agent 11.0/天 | Local-first workbench for auditable AI datasets, traceable business metrics, and human-app |

| [franzenzenhofer/big-arrow-on-the-screen](https://github.com/franzenzenhofer/big-arrow-on-the-screen) | **10.9** | 918 | 84天 | Swift | 📊 Data Agent 10.9/天 | Let your AI agents paint big arrows, boxes and text on your Mac screen. One CLI, click-thr |



### 🧑‍💼 Personal Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [agentverse-os/AgentVerse-OS](https://github.com/agentverse-os/AgentVerse-OS) | **13.0** | 1,416 | 109天 | Rust | 🧑‍💼 Personal Agent 13.0/天 | Personal cloud OS for a developer and their AI agents on a single server. One-command inst |

| [hardenrun/aif](https://github.com/hardenrun/aif) | **12.9** | 1,966 | 152天 | — | 🧑‍💼 Personal Agent 12.9/天 | On device Firewall for Coding and Personal Agents |

| [TobyWang1996/animon](https://github.com/TobyWang1996/animon) | **12.0** | 450 | 47天 | Python | 🧑‍💼 Personal Agent 12.0/天 | A character-based AI companion prototype with local memory and optional voice interaction. |

| [BotHarness/DeepSeekBot](https://github.com/BotHarness/DeepSeekBot) | **10.9** | 1,149 | 105天 | TypeScript | 🧑‍💼 Personal Agent 10.9/天 | Open-source GrokBot alternative built on DeepSeek Harness. Build your personal bot team: m |

| [chenkezhen480/dsh-world](https://github.com/chenkezhen480/dsh-world) | **10.5** | 717 | 68天 | TypeScript | 🧑‍💼 Personal Agent 10.5/天 | 给TA一个完整的世界（基于液态神经网络的自演化情绪，自唤醒的主动世界线，记忆架构，多对外渠道，多世界实例运转等多项能力）将你的dsh改造为面向个人陪伴场景下的Personal Ag |

| [Chisiki1/muse-agent-operations-kit](https://github.com/Chisiki1/muse-agent-operations-kit) | **10.1** | 503 | 50天 | Python | 🧑‍💼 Personal Agent 10.1/天 | An adoption kit for operating a personal AI agent (Muse) over time: a self-improvement loo |

| [wudilyy999/owndesk](https://github.com/wudilyy999/owndesk) | **9.7** | 599 | 62天 | TypeScript | 🧑‍💼 Personal Agent 9.7/天 | Self-hosted personal computer agent with a live desktop, human handoff and reusable manual |

| [qybaihe/botark](https://github.com/qybaihe/botark) | **8.3** | 483 | 58天 | TypeScript | 🧑‍💼 Personal Agent 8.3/天 | All your personal AI agents (Grok Bot, ChatGPT Dot, Meta Muse, Hark & Hermes) in one nativ |



### 📚 学习手册 / Handbook（2）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [amitshekhariitbhu/ai-system-design](https://github.com/amitshekhariitbhu/ai-system-design) | **13.3** | 1,287 | 97天 | Markdown | 📚 学习手册 / Handbook 13.3/天 | AI System Design - Learn how to design AI systems built on LLMs, RAG, and AI Agents step b |

| [scottstts/Threejs-Awesome-Graphics-Agent-Skills](https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills) | **12.0** | 1,244 | 194天 | JavaScript | 📚 学习手册 / Handbook 12.0/天 | A three.js agent skills for producing awesome graphics for scenes and games |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 3011.5 | — | 3011.5 | 631.8 | 48,184 | agent | ✅ |

| [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go) | 2208.0 | 2208.0 | 1300.8 | 1311.5 | 87,155 | agent | ✅ |

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 1536.2 | — | 1536.2 | 622.8 | 43,015 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1104.6 | — | 1104.6 | 630.8 | 223,128 | agent | ✅ |

| [Ebony-Vinyl/dsh-our-free-model](https://github.com/Ebony-Vinyl/dsh-our-free-model) | 1058.8 | — | 1058.8 | 355.9 | 103,765 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 961.6 | — | 401.1 | 961.6 | 23,261 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 545.5 | — | 545.5 | 350.9 | 54,004 | agent | ✅ |

| [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | 544.8 | — | 180.7 | 544.8 | 16,807 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 466.9 | — | 466.9 | 183.9 | 91,515 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 424.5 | — | 424.5 | 11.0 | 25,897 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 400.4 | — | 400.4 | 89.0 | 33,630 | agent | ✅ |

| [PopostAI/popost](https://github.com/PopostAI/popost) | 393.9 | — | 333.3 | 393.9 | 14,000 | agent | ✅ |

| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 374.9 | — | 165.3 | 374.9 | 19,674 | agent | ✅ |

| [hridaya423/kelvin](https://github.com/hridaya423/kelvin) | 354.9 | — | 62.7 | 354.9 | 1,692 | agent | ✅ |

| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 352.7 | — | 352.7 | 133.9 | 15,517 | agent | ✅ |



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
