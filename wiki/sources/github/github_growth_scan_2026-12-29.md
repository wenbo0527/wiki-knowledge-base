---
title: GITHUB GROWTH SCAN 2026-12-29
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-29
---


# GitHub 增长扫描报告（2026-12-29）


> **生成时间**：2026-12-29 01:34 CST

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

| 命中增长阈值 | 20 |
| 本次自动订阅 | **16** |

| 现有订阅总数 | 155 → 171 |

| 基线快照仓库数 | 348 → 349 |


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

| [DevnorsAI/devnors-data-mcp](https://github.com/DevnorsAI/devnors-data-mcp) | **8.0** | 1,010 | 157天 | Python | 📊 Data Agent 8.0/天 | MCP Server：让 AI Agent 用一个 API Key 调用中国数据——裁判文书检索、法律法规、企业工商信息查询与企业风险、海关编码（HS编码）、论文与专利检索、招投标 |



### 📊 Data Agent（7）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [ant-intl/BizAgentBench](https://github.com/ant-intl/BizAgentBench) | **18.0** | 465 | 75天 | Python | 📊 Data Agent 18.0/天 | Deterministic multi-turn benchmark for long-horizon real-world business agents (789 policy |

| [AmphionTeam/AmphionLive](https://github.com/AmphionTeam/AmphionLive) | **13.0** | 539 | 46天 | Python | 📊 Data Agent 13.0/天 | AmphionLive: An open-source full-duplex voice interaction agent. Open models, data, and ha |

| [chaw1/datakeel](https://github.com/chaw1/datakeel) | **11.5** | 759 | 66天 | Python | 📊 Data Agent 11.5/天 | Local-first workbench for auditable AI datasets, traceable business metrics, and human-app |

| [franzenzenhofer/big-arrow-on-the-screen](https://github.com/franzenzenhofer/big-arrow-on-the-screen) | **11.1** | 901 | 81天 | Swift | 📊 Data Agent 11.1/天 | Let your AI agents paint big arrows, boxes and text on your Mac screen. One CLI, click-thr |

| [rootSunc/CNEquity](https://github.com/rootSunc/CNEquity) | **11.0** | 1,272 | 183天 | Python | 📊 Data Agent 11.0/天 | 开源中国股市（A股）本地数据湖：沪深股票行情、A股股票数据与金融数据，面向量化研究、量化交易与回测，含财务数据、期货数据、资金流向、公告、指数行业与宏观。86个日更数据集，复权与历 |

| [ray-r-ren/agent-apprenticeship](https://github.com/ray-r-ren/agent-apprenticeship) | **8.1** | 1,564 | 192天 | Python | 📊 Data Agent 8.1/天 | The living ecosystem where AI agents complete tasks through workflow loops, improve throug |

| [DevnorsAI/devnors-data-mcp](https://github.com/DevnorsAI/devnors-data-mcp) | **8.0** | 1,010 | 157天 | Python | 📊 Data Agent 8.0/天 | MCP Server：让 AI Agent 用一个 API Key 调用中国数据——裁判文书检索、法律法规、企业工商信息查询与企业风险、海关编码（HS编码）、论文与专利检索、招投标 |



### 🧑‍💼 Personal Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [agentverse-os/AgentVerse-OS](https://github.com/agentverse-os/AgentVerse-OS) | **13.3** | 1,415 | 106天 | Rust | 🧑‍💼 Personal Agent 13.3/天 | Personal cloud OS for a developer and their AI agents on a single server. One-command inst |

| [hardenrun/aif](https://github.com/hardenrun/aif) | **13.2** | 1,966 | 149天 | — | 🧑‍💼 Personal Agent 13.2/天 | On device Firewall for Coding and Personal Agents |

| [raullenchai/esp32-thinks](https://github.com/raullenchai/esp32-thinks) | **12.0** | 286 | 76天 | Shell | 🧑‍💼 Personal Agent 12.0/天 | A multi-model Muse: personal AI voice assistant on ESP32 - wake word or knob, any OpenAI-c |

| [BotHarness/DeepSeekBot](https://github.com/BotHarness/DeepSeekBot) | **11.2** | 1,143 | 102天 | TypeScript | 🧑‍💼 Personal Agent 11.2/天 | Open-source GrokBot alternative built on DeepSeek Harness. Build your personal bot team: m |

| [chenkezhen480/dsh-world](https://github.com/chenkezhen480/dsh-world) | **10.8** | 705 | 65天 | TypeScript | 🧑‍💼 Personal Agent 10.8/天 | 给TA一个完整的世界（基于液态神经网络的自演化情绪，自唤醒的主动世界线，记忆架构，多对外渠道，多世界实例运转等多项能力）将你的dsh改造为面向个人陪伴场景下的Personal Ag |

| [Chisiki1/muse-agent-operations-kit](https://github.com/Chisiki1/muse-agent-operations-kit) | **10.6** | 497 | 47天 | Python | 🧑‍💼 Personal Agent 10.6/天 | An adoption kit for operating a personal AI agent (Muse) over time: a self-improvement loo |

| [wudilyy999/owndesk](https://github.com/wudilyy999/owndesk) | **10.2** | 599 | 59天 | TypeScript | 🧑‍💼 Personal Agent 10.2/天 | Self-hosted personal computer agent with a live desktop, human handoff and reusable manual |

| [qybaihe/botark](https://github.com/qybaihe/botark) | **10.0** | 468 | 55天 | TypeScript | 🧑‍💼 Personal Agent 10.0/天 | All your personal AI agents (Grok Bot, ChatGPT Dot, Meta Muse, Hark & Hermes) in one nativ |



### 📚 学习手册 / Handbook（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [amitshekhariitbhu/ai-system-design](https://github.com/amitshekhariitbhu/ai-system-design) | **13.4** | 1,264 | 94天 | Markdown | 📚 学习手册 / Handbook 13.4/天 | AI System Design - Learn how to design AI systems built on LLMs, RAG, and AI Agents step b |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 3546.8 | — | 3546.8 | 897.3 | 46,109 | agent | ✅ |

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 1643.1 | — | 1643.1 | 891.3 | 41,077 | agent | ✅ |

| [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go) | 1631.5 | — | 1299.6 | 1631.5 | 83,175 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1110.7 | — | 1110.7 | 580.2 | 221,022 | agent | ✅ |

| [Ebony-Vinyl/dsh-our-free-model](https://github.com/Ebony-Vinyl/dsh-our-free-model) | 1080.4 | — | 1080.4 | 238.1 | 102,642 | agent | ✅ |

| [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | 852.2 | — | 167.4 | 852.2 | 15,067 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 552.8 | — | 552.8 | 307.1 | 53,070 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 470.3 | — | 470.3 | 256.1 | 90,777 | agent | ✅ |

| [doorlessai/stickman-video-director](https://github.com/doorlessai/stickman-video-director) | 454.1 | — | 103.1 | 454.1 | 15,160 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 445.6 | — | 445.6 | 42.0 | 25,842 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 411.8 | — | 411.8 | 85.0 | 33,353 | agent | ✅ |

| [PycKamil/skyfall](https://github.com/PycKamil/skyfall) | 404.8 | — | 404.8 | 104.0 | 3,238 | data_agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 401.0 | — | 401.0 | 231.1 | 22,054 | agent | ✅ |

| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 365.3 | — | 365.3 | 116.0 | 14,979 | agent | ✅ |

| [PopostAI/popost](https://github.com/PopostAI/popost) | 348.1 | — | 317.6 | 348.1 | 12,385 | agent | ✅ |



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
