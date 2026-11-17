---
title: GITHUB GROWTH SCAN 2026-11-17
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-11-17
---


# GitHub 增长扫描报告（2026-11-17）


> **生成时间**：2026-11-17 14:31 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 233 |
| 有效候选（去噪后）| 233 |

| 命中增长阈值 | 117 |
| 本次自动订阅 | **31** |

| 现有订阅总数 | 35 → 66 |

| 基线快照仓库数 | 233 → 233 |


## 二、各分类阈值

| 分类 | 最低 ⭐/天 | 最低总 stars | 单次上限 |
|:---|---:|---:|---:|

| 🤖 Agent | 25.0 | 500 | 8 |

| 📊 Data Agent | 8.0 | 200 | 8 |

| 🧑‍💼 Personal Agent | 8.0 | 200 | 8 |

| 📚 学习手册 / Handbook | 12.0 | 300 | 8 |

| 🔥 通用爆发线 | 300.0 | — | — |


## 三、本次命中（自动订阅）


### 🤖 Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | **1471.6** | 23,546 | 16天 | TypeScript | 爆发 1471.6/天 · 🤖 Agent 1471.6/天 | Towards a More Autonomous Agent System |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | **1217.4** | 192,353 | 158天 | JavaScript | 爆发 1217.4/天 · 🤖 Agent 1217.4/天 | Makes your AI agent think like the laziest senior dev in the room. The best code is the co |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | **743.6** | 9,667 | 13天 | — | 爆发 743.6/天 · 🤖 Agent 743.6/天 | Agent skills |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | **711.5** | 27,747 | 39天 | JavaScript | 爆发 711.5/天 · 🤖 Agent 711.5/天 | An agent skill for creating detailed, interactive isometric illustrations of real-world ma |

| [yetone/magpie](https://github.com/yetone/magpie) | **699.2** | 37,758 | 54天 | Go | 爆发 699.2/天 · 🤖 Agent 699.2/天 | Every agent's model. One place. Codex on DeepSeek, Claude Code on Kimi, from the menu bar. |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | **607.0** | 20,484 | 64天 | Python | Trending榜 4249⭐/week · 爆发 607.0/天 · 🤖 Agent 607.0/天 | Open-source plugin for designing and reviewing software with agents |

| [hitkeeen/blender-ai-mcp-addon](https://github.com/hitkeeen/blender-ai-mcp-addon) | **573.2** | 2,293 | 4天 | — | 爆发 573.2/天 · 🤖 Agent 573.2/天 | AI assistant and MCP server for Blender: visual chat, scene tools, multi-agent workflows.  |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | **490.9** | 74,127 | 151天 | JavaScript | 爆发 490.9/天 · 🤖 Agent 490.9/天 | A coding-agent skill for multi-phase security audits with independently verified, machine- |



### 📊 Data Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [HelixDB/helix-foundry](https://github.com/HelixDB/helix-foundry) | **52.0** | 2,131 | 41天 | Go | 📊 Data Agent 52.0/天 | Connect your company's data, let an agent draft an ontology over it, and load it into Heli |

| [IPedrax/BIMCraft](https://github.com/IPedrax/BIMCraft) | **34.9** | 1,116 | 32天 | Rust | 📊 Data Agent 34.9/天 | BIMCraft: building information modeling; an open-source, clean-room take on the Revit work |

| [liujh0729-jpg/AI-enterprise-OEM](https://github.com/liujh0729-jpg/AI-enterprise-OEM) | **34.2** | 444 | 13天 | TypeScript | 📊 Data Agent 34.2/天 | 项目简介：AI企业服务，包括Agent、营销、内容创作、CRM、OA、BI、RPA、邮箱、OKR等，支持财税、供销网络、法律服务、智库、物流、灵活用工、跨境出海等。支持SNS商务人 |

| [reacher-z/Awesome-CUA](https://github.com/reacher-z/Awesome-CUA) | **31.1** | 994 | 32天 | Python | 📊 Data Agent 31.1/天 | Open, source-backed catalog of computer-use agents: reviewed papers, GUI models, datasets, |

| [Hithink-Tech-Org/Financial-API](https://github.com/Hithink-Tech-Org/Financial-API) | **25.8** | 4,161 | 161天 | TypeScript | 📊 Data Agent 25.8/天 | 同花顺官方 A股金融数据服务，提供股票实时行情、历史行情、财务报表、指数、板块、涨停等数据，适用于 AI Agent、量化研究和应用开发，支持 API、MCP、CLI 和 Pyth |

| [franzenzenhofer/big-arrow-on-the-screen](https://github.com/franzenzenhofer/big-arrow-on-the-screen) | **22.5** | 879 | 39天 | Swift | 📊 Data Agent 22.5/天 | Let your AI agents paint big arrows, boxes and text on your Mac screen. One CLI, click-thr |

| [Future-Proof-DS/interactive-ai-ml-tools](https://github.com/Future-Proof-DS/interactive-ai-ml-tools) | **20.4** | 285 | 14天 | — | 📊 Data Agent 20.4/天 | Free interactive tools for data scientists to learn MLOps, ML system design and agentic an |

| [ruc-datalab/EvoOntology](https://github.com/ruc-datalab/EvoOntology) | **19.5** | 1,230 | 63天 | Python | 📊 Data Agent 19.5/天 | EvoOntology: A Self-Evolving Ontology Layer for Data Agents ⚙️ EvoOntology插件为Claude Code/C |



### 🧑‍💼 Personal Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [CopilotKit/openfuse](https://github.com/CopilotKit/openfuse) | **105.0** | 6,508 | 62天 | TypeScript | 🧑‍💼 Personal Agent 105.0/天 | A personal agent with a browser, terminal, files, and work that keeps going built with Cop |

| [nano-muse/nanoMuse](https://github.com/nano-muse/nanoMuse) | **64.4** | 3,542 | 55天 | Swift | 🧑‍💼 Personal Agent 64.4/天 | nanoMuse: an open-source personal agent for every device you own. One agent with a name an |

| [simplexai-labs/linger](https://github.com/simplexai-labs/linger) | **58.7** | 411 | 7天 | TypeScript | 🧑‍💼 Personal Agent 58.7/天 | Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  We aim to break Big T |

| [n8n-io/nod](https://github.com/n8n-io/nod) | **40.7** | 2,116 | 52天 | TypeScript | 🧑‍💼 Personal Agent 40.7/天 | Open source personal agent with its own computer. It chases invoices, preps your calls and |

| [rociiu/talorys](https://github.com/rociiu/talorys) | **39.7** | 1,469 | 37天 | TypeScript | 🧑‍💼 Personal Agent 39.7/天 | Your personal AI agent in your own Cloudflare account. Chat, memory, tasks, notes and sche |

| [2SinceJuly/SkyDot](https://github.com/2SinceJuly/SkyDot) | **33.3** | 200 | 6天 | TypeScript | 🧑‍💼 Personal Agent 33.3/天 | SkyDot: self-hosted personal AI assistant and team workbench |

| [davidondrej/skills](https://github.com/davidondrej/skills) | **29.8** | 4,328 | 145天 | Shell | 🧑‍💼 Personal Agent 29.8/天 | access to david ondrej's personal agent skills |

| [hardenrun/aif](https://github.com/hardenrun/aif) | **18.2** | 1,963 | 108天 | — | 🧑‍💼 Personal Agent 18.2/天 | On device Firewall for Coding and Personal Agents |



### 📚 学习手册 / Handbook（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [UnderleveledBuilder/awesome-short-drama-skills](https://github.com/UnderleveledBuilder/awesome-short-drama-skills) | **72.4** | 2,460 | 34天 | HTML | 📚 学习手册 / Handbook 72.4/天 | AI 短剧 · 漫剧 Skill（技能包）精选：剧本、改编、分镜、Seedance / 可灵 / MiniMax 视频提示词，千问、豆包、龙虾 OpenClaw、WorkBuddy |

| [goodnight000/api-anything](https://github.com/goodnight000/api-anything) | **67.9** | 3,396 | 50天 | TypeScript | 📚 学习手册 / Handbook 67.9/天 | Turn any website into an API your agent can call. Learns from the site's own frontend, hea |

| [ZJU-REAL/Easel](https://github.com/ZJU-REAL/Easel) | **58.4** | 4,733 | 81天 | Python | 📚 学习手册 / Handbook 58.4/天 | An open-source AI agent for social media — discover trends, create content, publish everyw |

| [aliyun/ai-agent-handbook](https://github.com/aliyun/ai-agent-handbook) | **51.5** | 3,400 | 66天 | JavaScript | 📚 学习手册 / Handbook 51.5/天 | A practical guide to building enterprise AI agents across their full lifecycle. |

| [zhuyansen/awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) | **43.9** | 2,241 | 51天 | — | 📚 学习手册 / Handbook 43.9/天 | Open-source skills and toolkits that let Claude Code, Codex and other coding agents make v |

| [undefined-ui/second-brain-os](https://github.com/undefined-ui/second-brain-os) | **22.6** | 1,583 | 70天 | HTML | 📚 学习手册 / Handbook 22.6/天 | Guides and resources for AI engineers: an agents course, five handbooks, a hands-on second |

| [Future-Proof-DS/interactive-ai-ml-tools](https://github.com/Future-Proof-DS/interactive-ai-ml-tools) | **20.4** | 285 | 14天 | — | 📊 Data Agent 20.4/天 | Free interactive tools for data scientists to learn MLOps, ML system design and agentic an |

| [sno-ai/sno-station-skills](https://github.com/sno-ai/sno-station-skills) | **18.4** | 865 | 47天 | Shell | 📚 学习手册 / Handbook 18.4/天 | Sno: Smart agents. Senior habits. Better every day. Open-source skills that make Claude Co |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 1471.6 | — | 1471.6 | 0.0 | 23,546 | agent | — |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1217.4 | — | 1217.4 | 0.0 | 192,353 | agent | — |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 743.6 | — | 743.6 | 0.0 | 9,667 | agent | — |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 711.5 | — | 711.5 | 0.0 | 27,747 | agent | — |

| [yetone/magpie](https://github.com/yetone/magpie) | 699.2 | — | 699.2 | 2.0 | 37,758 | agent | — |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 607.0 | 607.0 | 320.1 | 2.0 | 20,484 | agent | — |

| [hitkeeen/blender-ai-mcp-addon](https://github.com/hitkeeen/blender-ai-mcp-addon) | 573.2 | — | 573.2 | 2.0 | 2,293 | agent | — |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 490.9 | — | 490.9 | 0.0 | 74,127 | agent | — |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 402.6 | — | 402.6 | 0.0 | 24,557 | agent | — |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 315.5 | — | 315.5 | 0.0 | 9,782 | agent/handbook | — |

| [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | 275.0 | — | 275.0 | 0.0 | 30,250 | agent | — |

| [qybaihe/bla](https://github.com/qybaihe/bla) | 259.7 | — | 259.7 | 0.0 | 5,972 | agent | — |

| [lexmount/moli](https://github.com/lexmount/moli) | 243.8 | — | 243.8 | 0.0 | 23,890 | agent | — |

| [xai-org/grok-build](https://github.com/xai-org/grok-build) | 222.3 | — | 222.3 | 0.0 | 27,791 | agent | — |

| [Jakeschincariol/replica-skill](https://github.com/Jakeschincariol/replica-skill) | 218.6 | — | 218.6 | 0.0 | 9,620 | agent | — |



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
