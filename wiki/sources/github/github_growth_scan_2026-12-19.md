---
title: GITHUB GROWTH SCAN 2026-12-19
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-19
---


# GitHub 增长扫描报告（2026-12-19）


> **生成时间**：2026-12-19 01:35 CST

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

| 命中增长阈值 | 10 |
| 本次自动订阅 | **10** |

| 现有订阅总数 | 155 → 165 |

| 基线快照仓库数 | 316 → 319 |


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

| [arwidcool/BetterSPICE](https://github.com/arwidcool/BetterSPICE) | **27.0** | 780 | 41天 | Rust | 🤖 Agent 27.0/天 | Free, open-source circuit simulator that runs while you draw. Wires show their voltage liv |



### 📊 Data Agent（2）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [agentscope-ai/QwenPaw-Data](https://github.com/agentscope-ai/QwenPaw-Data) | **22.0** | 309 | 158天 | Python | 📊 Data Agent 22.0/天 | Agentic enterprise data analytics: semantic grounding (DataBridge), reusable methods (Skil |

| [ray-r-ren/agent-apprenticeship](https://github.com/ray-r-ren/agent-apprenticeship) | **8.6** | 1,565 | 182天 | Python | 📊 Data Agent 8.6/天 | The living ecosystem where AI agents complete tasks through workflow loops, improve throug |



### 🧑‍💼 Personal Agent（7）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [deemo0666/pallas-agent](https://github.com/deemo0666/pallas-agent) | **88.0** | 406 | 33天 | Swift | 🧑‍💼 Personal Agent 88.0/天 | Personal AI agent for iPhone, iPad & Mac — operates your signed-in apps without passwords, |

| [chenkezhen480/dsh-world](https://github.com/chenkezhen480/dsh-world) | **12.0** | 660 | 55天 | TypeScript | 🧑‍💼 Personal Agent 12.0/天 | 给TA一个完整的世界（基于液态神经网络的自演化情绪，自唤醒的主动世界线，记忆架构，配套的压缩策略，人设卡，多对外渠道，多世界实例运转等多项能力）将你的dsh改造为面向个人陪伴场景下 |

| [TobyWang1996/animon](https://github.com/TobyWang1996/animon) | **10.1** | 345 | 34天 | Python | 🧑‍💼 Personal Agent 10.1/天 | A character-based AI companion prototype with local memory and optional voice interaction. |

| [2SinceJuly/SkyDot](https://github.com/2SinceJuly/SkyDot) | **9.6** | 365 | 38天 | TypeScript | 🧑‍💼 Personal Agent 9.6/天 | SkyDot: self-hosted personal AI assistant and team workbench |

| [composio-community/open-dot](https://github.com/composio-community/open-dot) | **9.3** | 745 | 80天 | TypeScript | 🧑‍💼 Personal Agent 9.3/天 | Open-source personal AI agents that work on their own, on their own computers. Mac app, Op |

| [Crokily/pi-durable-bot](https://github.com/Crokily/pi-durable-bot) | **9.3** | 472 | 51天 | TypeScript | 🧑‍💼 Personal Agent 9.3/天 | The open-source Grok Bot, without the app. The full personal agent, right inside the chat  |

| [pinganbbOvO/ai-companion-kit](https://github.com/pinganbbOvO/ai-companion-kit) | **8.2** | 580 | 71天 | JavaScript | 🧑‍💼 Personal Agent 8.2/天 | 给你的 AI 一副身体，和一点人味 —— 会记事、会看场合的 QQ 陪聊 + 能控制安卓手机的 MCP |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 9910.7 | — | 9910.7 | 5242.8 | 29,732 | agent | ✅ |

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 2142.3 | — | 2142.3 | 1064.8 | 32,135 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1142.4 | — | 1142.4 | 663.9 | 215,911 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 583.8 | — | 583.8 | 339.9 | 50,207 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 533.4 | — | 533.4 | 19.0 | 25,605 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 485.0 | — | 485.0 | 249.9 | 88,756 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 455.6 | — | 455.6 | 349.9 | 20,503 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 447.9 | — | 447.9 | 72.0 | 31,799 | agent | ✅ |

| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 429.5 | — | 429.5 | 399.9 | 13,314 | agent | ✅ |

| [CopilotKit/OpenBot](https://github.com/CopilotKit/OpenBot) | 377.9 | — | 132.4 | 377.9 | 16,290 | agent | ✅ |

| [nexu-io/opengame](https://github.com/nexu-io/opengame) | 313.0 | — | 313.0 | 90.0 | 7,199 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 296.8 | — | 296.8 | 112.0 | 18,402 | agent/handbook | ✅ |

| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 291.7 | — | 291.7 | 159.0 | 7,877 | agent | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 287.2 | — | 287.2 | 104.0 | 27,571 | agent | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 272.9 | — | 272.9 | 13.0 | 25,108 | agent | ✅ |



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
