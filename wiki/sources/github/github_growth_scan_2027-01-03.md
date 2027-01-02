---
title: GITHUB GROWTH SCAN 2027-01-03
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2027-01-03
---


# GitHub 增长扫描报告（2027-01-03）


> **生成时间**：2027-01-03 01:35 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 265 |
| 有效候选（去噪后）| 265 |

| 命中增长阈值 | 18 |
| 本次自动订阅 | **16** |

| 现有订阅总数 | 155 → 171 |

| 基线快照仓库数 | 360 → 362 |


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

| [DevnorsAI/devnors-data-mcp](https://github.com/DevnorsAI/devnors-data-mcp) | **13.0** | 1,066 | 162天 | Python | 📊 Data Agent 13.0/天 | MCP Server：让 AI Agent 用一个 API Key 调用中国数据——裁判文书检索、法律法规、企业工商信息查询与企业风险、海关编码（HS编码）、论文与专利检索、招投标 |



### 📊 Data Agent（7）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [yzsind/wodenbase](https://github.com/yzsind/wodenbase) | **14.0** | 642 | 46天 | Rust | 📊 Data Agent 14.0/天 | A high-performance MySQL-compatible database for HTAP and AI agents  Mixed transactional a |

| [ruc-datalab/EvoOntology](https://github.com/ruc-datalab/EvoOntology) | **13.7** | 1,497 | 109天 | Python | 📊 Data Agent 13.7/天 | EvoOntology: A Self-Evolving Ontology Layer for Data Agents ⚙️ EvoOntology插件为Claude Code/C |

| [DevnorsAI/devnors-data-mcp](https://github.com/DevnorsAI/devnors-data-mcp) | **13.0** | 1,066 | 162天 | Python | 📊 Data Agent 13.0/天 | MCP Server：让 AI Agent 用一个 API Key 调用中国数据——裁判文书检索、法律法规、企业工商信息查询与企业风险、海关编码（HS编码）、论文与专利检索、招投标 |

| [openbin-ai/binny](https://github.com/openbin-ai/binny) | **12.0** | 365 | 84天 | Go | 📊 Data Agent 12.0/天 | BINNY: an open source agent harness for reverse engineering. Plug in any model, or a local |

| [liujh0729-jpg/AI-enterprise-OEM](https://github.com/liujh0729-jpg/AI-enterprise-OEM) | **11.3** | 678 | 60天 | TypeScript | 📊 Data Agent 11.3/天 | 项目简介：AI企业服务，包括Agent、营销、内容创作、CRM、OA、BI、RPA、邮箱、OKR等，支持财税、供销网络、法律服务、智库、物流、灵活用工、跨境出海等。支持SNS商务人 |

| [chaw1/datakeel](https://github.com/chaw1/datakeel) | **10.7** | 758 | 71天 | Python | 📊 Data Agent 10.7/天 | Local-first workbench for auditable AI datasets, traceable business metrics, and human-app |

| [franzenzenhofer/big-arrow-on-the-screen](https://github.com/franzenzenhofer/big-arrow-on-the-screen) | **10.7** | 923 | 86天 | Swift | 📊 Data Agent 10.7/天 | Let your AI agents paint big arrows, boxes and text on your Mac screen. One CLI, click-thr |



### 🧑‍💼 Personal Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [agentverse-os/AgentVerse-OS](https://github.com/agentverse-os/AgentVerse-OS) | **299.1** | 1,715 | 111天 | Rust | 🧑‍💼 Personal Agent 299.1/天 | Personal cloud OS for a developer and their AI agents on a single server. One-command inst |

| [NII-AI-Labs/roomii](https://github.com/NII-AI-Labs/roomii) | **21.0** | 378 | 18天 | JavaScript | 🧑‍💼 Personal Agent 21.0/天 | 一个住在你家里的 AI。在 4 GB 内存的 RK3528 上运行 Codex、Claude Code、Antigravity、WorkBuddy 和豆包 CLI。用手机交代任务， |

| [open-net-worth-ai/open-net-worth](https://github.com/open-net-worth-ai/open-net-worth) | **13.8** | 1,094 | 79天 | Python | 🧑‍💼 Personal Agent 13.8/天 | Self-hosted alternative to Claude and ChatGPT Personal Finance. An AI agent that manages y |

| [hardenrun/aif](https://github.com/hardenrun/aif) | **12.8** | 1,966 | 154天 | — | 🧑‍💼 Personal Agent 12.8/天 | On device Firewall for Coding and Personal Agents |

| [BotHarness/DeepSeekBot](https://github.com/BotHarness/DeepSeekBot) | **10.8** | 1,151 | 107天 | TypeScript | 🧑‍💼 Personal Agent 10.8/天 | Open-source GrokBot alternative built on DeepSeek Harness. Build your personal bot team: m |

| [chenkezhen480/dsh-world](https://github.com/chenkezhen480/dsh-world) | **10.4** | 731 | 70天 | TypeScript | 🧑‍💼 Personal Agent 10.4/天 | 给TA一个完整的世界（基于液态神经网络的自演化情绪，自唤醒的主动世界线，记忆架构，多对外渠道，多世界实例运转等多项能力）将你的dsh改造为面向个人陪伴场景下的Personal Ag |

| [Chisiki1/muse-agent-operations-kit](https://github.com/Chisiki1/muse-agent-operations-kit) | **9.7** | 505 | 52天 | Python | 🧑‍💼 Personal Agent 9.7/天 | An adoption kit for operating a personal AI agent (Muse) over time: a self-improvement loo |

| [wudilyy999/owndesk](https://github.com/wudilyy999/owndesk) | **9.4** | 600 | 64天 | TypeScript | 🧑‍💼 Personal Agent 9.4/天 | Self-hosted personal computer agent with a live desktop, human handoff and reusable manual |



### 📚 学习手册 / Handbook（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [amitshekhariitbhu/ai-system-design](https://github.com/amitshekhariitbhu/ai-system-design) | **13.1** | 1,296 | 99天 | Markdown | 📚 学习手册 / Handbook 13.1/天 | AI System Design - Learn how to design AI systems built on LLMs, RAG, and AI Agents step b |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 2737.7 | — | 2737.7 | 627.2 | 49,279 | agent | ✅ |

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 1474.4 | — | 1474.4 | 684.2 | 44,233 | agent | ✅ |

| [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go) | 1379.4 | — | 1303.7 | 1379.4 | 89,958 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1099.9 | — | 1099.9 | 701.2 | 224,383 | agent | ✅ |

| [Ebony-Vinyl/dsh-our-free-model](https://github.com/Ebony-Vinyl/dsh-our-free-model) | 1045.3 | — | 1045.3 | 403.1 | 104,526 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 709.2 | — | 410.1 | 709.2 | 24,604 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 538.5 | — | 538.5 | 189.1 | 54,393 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 464.3 | — | 464.3 | 300.1 | 91,932 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 411.4 | — | 411.4 | 13.0 | 25,918 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 392.7 | — | 392.7 | 74.0 | 33,769 | agent | ✅ |

| [doorlessai/stickman-video-director](https://github.com/doorlessai/stickman-video-director) | 386.1 | — | 108.0 | 386.1 | 16,415 | agent | ✅ |

| [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | 366.1 | — | 185.5 | 366.1 | 17,621 | agent | ✅ |

| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 343.0 | — | 343.0 | 170.0 | 15,776 | agent | ✅ |

| [PopostAI/popost](https://github.com/PopostAI/popost) | 331.5 | — | 331.5 | 297.1 | 14,587 | agent | ✅ |

| [NVIDIA/NOCA](https://github.com/NVIDIA/NOCA) | 307.1 | — | 95.9 | 307.1 | 15,725 | agent | ✅ |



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
