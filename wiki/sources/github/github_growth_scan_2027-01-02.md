---
title: GITHUB GROWTH SCAN 2027-01-02
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2027-01-02
---


# GitHub 增长扫描报告（2027-01-02）


> **生成时间**：2027-01-02 01:35 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 264 |
| 有效候选（去噪后）| 264 |

| 命中增长阈值 | 20 |
| 本次自动订阅 | **18** |

| 现有订阅总数 | 155 → 173 |

| 基线快照仓库数 | 357 → 360 |


## 二、各分类阈值

| 分类 | 最低 ⭐/天 | 最低总 stars | 单次上限 |
|:---|---:|---:|---:|

| 🤖 Agent | 25.0 | 500 | 8 |

| 📊 Data Agent | 8.0 | 200 | 8 |

| 🧑‍💼 Personal Agent | 8.0 | 200 | 8 |

| 📚 学习手册 / Handbook | 12.0 | 300 | 8 |

| 🔥 通用爆发线 | 300.0 | — | — |


## 三、本次命中（自动订阅）


### 🤖 Agent（2）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [nexu-io/opengame](https://github.com/nexu-io/opengame) | **225.0** | 8,325 | 37天 | TypeScript | 🤖 Agent 225.0/天 | The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding a |

| [hujjun/mcd-saver-strategist](https://github.com/hujjun/mcd-saver-strategist) | **93.0** | 1,230 | 84天 | Python | 🤖 Agent 93.0/天 | 麦当劳省钱点餐助手（麦门精算师）｜麦当劳优惠券组合优化 Skill：拉取麦当劳菜单与全部可用优惠券，算出最省的点餐组合，巨无霸套餐 ¥47 → ¥21.9（省 53%）。McDon |



### 📊 Data Agent（7）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [Isabellaalekseev/reworkd](https://github.com/Isabellaalekseev/reworkd) | **71.4** | 643 | 9天 | Rust | 📊 Data Agent 71.4/天 | Reworkd; AI agent platform for web data extraction; automated schema generation, structure |

| [feigeCode/navop](https://github.com/feigeCode/navop) | **14.3** | 2,505 | 175天 | Rust | 📊 Data Agent 14.3/天 | Native desktop workspace for databases, servers, and AI — built with Rust and GPUI. No Web |

| [ruc-datalab/EvoOntology](https://github.com/ruc-datalab/EvoOntology) | **13.9** | 1,496 | 108天 | Python | 📊 Data Agent 13.9/天 | EvoOntology: A Self-Evolving Ontology Layer for Data Agents ⚙️ EvoOntology插件为Claude Code/C |

| [liujh0729-jpg/AI-enterprise-OEM](https://github.com/liujh0729-jpg/AI-enterprise-OEM) | **11.5** | 677 | 59天 | TypeScript | 📊 Data Agent 11.5/天 | 项目简介：AI企业服务，包括Agent、营销、内容创作、CRM、OA、BI、RPA、邮箱、OKR等，支持财税、供销网络、法律服务、智库、物流、灵活用工、跨境出海等。支持SNS商务人 |

| [franzenzenhofer/big-arrow-on-the-screen](https://github.com/franzenzenhofer/big-arrow-on-the-screen) | **10.9** | 923 | 85天 | Swift | 📊 Data Agent 10.9/天 | Let your AI agents paint big arrows, boxes and text on your Mac screen. One CLI, click-thr |

| [chaw1/datakeel](https://github.com/chaw1/datakeel) | **10.8** | 758 | 70天 | Python | 📊 Data Agent 10.8/天 | Local-first workbench for auditable AI datasets, traceable business metrics, and human-app |

| [ray-r-ren/agent-apprenticeship](https://github.com/ray-r-ren/agent-apprenticeship) | **8.0** | 1,562 | 196天 | Python | 📊 Data Agent 8.0/天 | The living ecosystem where AI agents complete tasks through workflow loops, improve throug |



### 🧑‍💼 Personal Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [open-net-worth-ai/open-net-worth](https://github.com/open-net-worth-ai/open-net-worth) | **14.0** | 1,095 | 78天 | Python | 🧑‍💼 Personal Agent 14.0/天 | Self-hosted alternative to Claude and ChatGPT Personal Finance. An AI agent that manages y |

| [agentverse-os/AgentVerse-OS](https://github.com/agentverse-os/AgentVerse-OS) | **12.9** | 1,416 | 110天 | Rust | 🧑‍💼 Personal Agent 12.9/天 | Personal cloud OS for a developer and their AI agents on a single server. One-command inst |

| [hardenrun/aif](https://github.com/hardenrun/aif) | **12.8** | 1,966 | 153天 | — | 🧑‍💼 Personal Agent 12.8/天 | On device Firewall for Coding and Personal Agents |

| [BotHarness/DeepSeekBot](https://github.com/BotHarness/DeepSeekBot) | **10.8** | 1,150 | 106天 | TypeScript | 🧑‍💼 Personal Agent 10.8/天 | Open-source GrokBot alternative built on DeepSeek Harness. Build your personal bot team: m |

| [chenkezhen480/dsh-world](https://github.com/chenkezhen480/dsh-world) | **10.5** | 722 | 69天 | TypeScript | 🧑‍💼 Personal Agent 10.5/天 | 给TA一个完整的世界（基于液态神经网络的自演化情绪，自唤醒的主动世界线，记忆架构，多对外渠道，多世界实例运转等多项能力）将你的dsh改造为面向个人陪伴场景下的Personal Ag |

| [Chisiki1/muse-agent-operations-kit](https://github.com/Chisiki1/muse-agent-operations-kit) | **9.9** | 504 | 51天 | Python | 🧑‍💼 Personal Agent 9.9/天 | An adoption kit for operating a personal AI agent (Muse) over time: a self-improvement loo |

| [wudilyy999/owndesk](https://github.com/wudilyy999/owndesk) | **9.5** | 599 | 63天 | TypeScript | 🧑‍💼 Personal Agent 9.5/天 | Self-hosted personal computer agent with a live desktop, human handoff and reusable manual |

| [TobyWang1996/animon](https://github.com/TobyWang1996/animon) | **9.4** | 450 | 48天 | Python | 🧑‍💼 Personal Agent 9.4/天 | A character-based AI companion prototype with local memory and optional voice interaction. |



### 📚 学习手册 / Handbook（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [amitshekhariitbhu/ai-system-design](https://github.com/amitshekhariitbhu/ai-system-design) | **13.2** | 1,291 | 98天 | Markdown | 📚 学习手册 / Handbook 13.2/天 | AI System Design - Learn how to design AI systems built on LLMs, RAG, and AI Agents step b |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 2861.9 | — | 2861.9 | 467.9 | 48,652 | agent | ✅ |

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 1501.7 | — | 1501.7 | 533.9 | 43,549 | agent | ✅ |

| [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go) | 1423.8 | — | 1302.6 | 1423.8 | 88,579 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1101.9 | — | 1101.9 | 553.9 | 223,682 | agent | ✅ |

| [Ebony-Vinyl/dsh-our-free-model](https://github.com/Ebony-Vinyl/dsh-our-free-model) | 1051.7 | — | 1051.7 | 358.0 | 104,123 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 633.9 | — | 405.0 | 633.9 | 23,895 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 542.0 | — | 542.0 | 200.0 | 54,204 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 465.1 | — | 465.1 | 117.0 | 91,632 | agent | ✅ |

| [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | 447.9 | — | 183.6 | 447.9 | 17,255 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 417.8 | — | 417.8 | 8.0 | 25,905 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 396.4 | — | 396.4 | 65.0 | 33,695 | agent | ✅ |

| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 356.0 | — | 166.9 | 356.0 | 20,030 | agent | ✅ |

| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 346.8 | — | 346.8 | 89.0 | 15,606 | agent | ✅ |

| [PopostAI/popost](https://github.com/PopostAI/popost) | 332.3 | — | 332.3 | 290.0 | 14,290 | agent | ✅ |

| [PycKamil/skyfall](https://github.com/PycKamil/skyfall) | 288.8 | — | 288.8 | 29.0 | 3,465 | data_agent | ✅ |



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
