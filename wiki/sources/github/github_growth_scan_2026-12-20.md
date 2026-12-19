---
title: GITHUB GROWTH SCAN 2026-12-20
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-20
---


# GitHub 增长扫描报告（2026-12-20）


> **生成时间**：2026-12-20 01:35 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 251 |
| 有效候选（去噪后）| 251 |

| 命中增长阈值 | 11 |
| 本次自动订阅 | **11** |

| 现有订阅总数 | 155 → 166 |

| 基线快照仓库数 | 319 → 321 |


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

| [Ebony-Vinyl/dsh-our-free-model](https://github.com/Ebony-Vinyl/dsh-our-free-model) | **1162.0** | 99,928 | 86天 | JavaScript | 爆发 1162.0/天 · 🤖 Agent 1162.0/天 | 无需其它操作，安装即可免费使用kimi k3.1pro，deepseek v4.1 flash等前沿模型，完全免费不限量，本地 AI 路由网关 + Agent 客户端接管：复用各家 |

| [StanislavV01/pdfctx](https://github.com/StanislavV01/pdfctx) | **60.0** | 849 | 22天 | Python | 🤖 Agent 60.0/天 | Document retrieval for AI agents (PDF, Word, PowerPoint, HTML). Same FinanceBench accuracy |



### 📊 Data Agent（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [ray-r-ren/agent-apprenticeship](https://github.com/ray-r-ren/agent-apprenticeship) | **8.5** | 1,564 | 183天 | Python | 📊 Data Agent 8.5/天 | The living ecosystem where AI agents complete tasks through workflow loops, improve throug |



### 🧑‍💼 Personal Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [Chisiki1/muse-agent-operations-kit](https://github.com/Chisiki1/muse-agent-operations-kit) | **16.0** | 443 | 38天 | Python | 🧑‍💼 Personal Agent 16.0/天 | An adoption kit for operating a personal AI agent (Muse) over time: a self-improvement loo |

| [wudilyy999/owndesk](https://github.com/wudilyy999/owndesk) | **11.4** | 571 | 50天 | TypeScript | 🧑‍💼 Personal Agent 11.4/天 | Self-hosted personal computer agent with a live desktop, human handoff and reusable manual |

| [qybaihe/botark](https://github.com/qybaihe/botark) | **11.0** | 378 | 46天 | TypeScript | 🧑‍💼 Personal Agent 11.0/天 | All your personal AI agents (Grok Bot, ChatGPT Dot, Meta Muse, Hark & Hermes) in one nativ |

| [TobyWang1996/animon](https://github.com/TobyWang1996/animon) | **9.6** | 335 | 35天 | Python | 🧑‍💼 Personal Agent 9.6/天 | A character-based AI companion prototype with local memory and optional voice interaction. |

| [2SinceJuly/SkyDot](https://github.com/2SinceJuly/SkyDot) | **9.4** | 365 | 39天 | TypeScript | 🧑‍💼 Personal Agent 9.4/天 | SkyDot: self-hosted personal AI assistant and team workbench |

| [composio-community/open-dot](https://github.com/composio-community/open-dot) | **9.2** | 745 | 81天 | TypeScript | 🧑‍💼 Personal Agent 9.2/天 | Open-source personal AI agents that work on their own, on their own computers. Mac app, Op |

| [Crokily/pi-durable-bot](https://github.com/Crokily/pi-durable-bot) | **9.2** | 476 | 52天 | TypeScript | 🧑‍💼 Personal Agent 9.2/天 | The open-source Grok Bot, without the app. The full personal agent, right inside the chat  |

| [pinganbbOvO/ai-companion-kit](https://github.com/pinganbbOvO/ai-companion-kit) | **8.1** | 580 | 72天 | JavaScript | 🧑‍💼 Personal Agent 8.1/天 | 给你的 AI 一副身体，和一点人味 —— 会记事、会看场合的 QQ 陪聊 + 能控制安卓手机的 MCP |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 8296.0 | — | 8296.0 | 3452.0 | 33,184 | agent | ✅ |

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 2060.8 | — | 2060.8 | 837.0 | 32,972 | agent | ✅ |

| [Ebony-Vinyl/dsh-our-free-model](https://github.com/Ebony-Vinyl/dsh-our-free-model) | 1162.0 | — | 1162.0 | n/a | 99,928 | agent | — |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1139.3 | — | 1139.3 | 555.0 | 216,466 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 579.9 | — | 579.9 | 248.0 | 50,455 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 522.7 | — | 522.7 | 9.0 | 25,614 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 483.5 | — | 483.5 | 205.0 | 88,961 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 448.6 | — | 448.6 | 132.0 | 20,635 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 443.2 | — | 443.2 | 112.0 | 31,911 | agent | ✅ |

| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 425.2 | — | 425.2 | 293.0 | 13,607 | agent | ✅ |

| [nexu-io/opengame](https://github.com/nexu-io/opengame) | 302.5 | — | 302.5 | 60.0 | 7,259 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 293.9 | — | 293.9 | 112.0 | 18,514 | agent/handbook | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 284.9 | — | 284.9 | 62.0 | 27,633 | agent | ✅ |

| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 283.6 | — | 283.6 | 63.0 | 7,940 | agent | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 270.0 | — | 270.0 | 0.0 | 25,108 | agent | ✅ |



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
