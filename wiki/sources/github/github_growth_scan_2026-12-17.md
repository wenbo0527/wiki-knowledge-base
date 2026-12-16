---
title: GITHUB GROWTH SCAN 2026-12-17
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-17
---


# GitHub 增长扫描报告（2026-12-17）


> **生成时间**：2026-12-17 01:34 CST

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

| 基线快照仓库数 | 313 → 314 |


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

| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | **16325.0** | 16,325 | 1天 | Python | 爆发 16325.0/天 · 🤖 Agent 16325.0/天 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voice + screen agent fo |



### 📊 Data Agent（3）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [bitcloud-ai/Bittune](https://github.com/bitcloud-ai/Bittune) | **13.0** | 627 | 131天 | TypeScript | 📊 Data Agent 13.0/天 | Local-first engineering agent that deploys, benchmarks and tunes vLLM/SGLang inference ser |

| [DevnorsAI/devnors-data-python](https://github.com/DevnorsAI/devnors-data-python) | **11.0** | 1,019 | 145天 | Python | 📊 Data Agent 11.0/天 | Devnors Data - Python SDK: 接口,数据API,裁判文书,Legal Case,法律法规,法条,Law Article,企业工商,Company Regis |

| [ray-r-ren/agent-apprenticeship](https://github.com/ray-r-ren/agent-apprenticeship) | **8.7** | 1,565 | 180天 | Python | 📊 Data Agent 8.7/天 | The living ecosystem where AI agents complete tasks through workflow loops, improve throug |



### 🧑‍💼 Personal Agent（6）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [GHSaiMo/antigravity-mobile](https://github.com/GHSaiMo/antigravity-mobile) | **12.0** | 248 | 98天 | Go | 🧑‍💼 Personal Agent 12.0/天 | Multigravity — Open-source (MIT) native iOS & Android mobile companion for Google Antigrav |

| [composio-community/open-dot](https://github.com/composio-community/open-dot) | **9.6** | 745 | 78天 | TypeScript | 🧑‍💼 Personal Agent 9.6/天 | Open-source personal AI agents that work on their own, on their own computers. Mac app, Op |

| [Crokily/pi-durable-bot](https://github.com/Crokily/pi-durable-bot) | **9.4** | 463 | 49天 | TypeScript | 🧑‍💼 Personal Agent 9.4/天 | The open-source Grok Bot, without the app. The full personal agent, right inside the chat  |

| [cesaroeduardo/clara-finance](https://github.com/cesaroeduardo/clara-finance) | **8.5** | 298 | 35天 | TypeScript | 🧑‍💼 Personal Agent 8.5/天 | Personal finance project with an agent like grandma. |

| [pinganbbOvO/ai-companion-kit](https://github.com/pinganbbOvO/ai-companion-kit) | **8.4** | 580 | 69天 | JavaScript | 🧑‍💼 Personal Agent 8.4/天 | 给你的 AI 一副身体，和一点人味 —— 会记事、会看场合的 QQ 陪聊 + 能控制安卓手机的 MCP |

| [nikships/muse-cli](https://github.com/nikships/muse-cli) | **8.0** | 232 | 94天 | Python | 🧑‍💼 Personal Agent 8.0/天 | CLI for your personal muse.ai AI agent: chat, side chats, feed, goals, ideas, and sessions |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 16325.0 | — | 16325.0 | n/a | 16,325 | agent | — |

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 2283.2 | — | 2283.2 | 1761.8 | 29,681 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1147.2 | — | 1147.2 | 773.9 | 214,526 | agent | ✅ |

| [Hithink-Tech-Org/Financial-API](https://github.com/Hithink-Tech-Org/Financial-API) | 634.9 | — | 33.8 | 634.9 | 6,413 | data_agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 589.1 | — | 589.1 | 387.0 | 49,484 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 555.6 | — | 555.6 | 26.0 | 25,558 | agent | ✅ |

| [Zaneris/passenger](https://github.com/Zaneris/passenger) | 521 | 521 | 27.6 | 388.0 | 1,793 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 487.5 | — | 487.5 | 317.0 | 88,235 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 458.6 | — | 458.6 | 88.0 | 31,642 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 450.0 | — | 450.0 | 240.0 | 19,349 | agent | ✅ |

| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | 435.7 | 435.7 | 85.7 | 294.0 | 12,941 | agent | ✅ |

| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 432.1 | — | 432.1 | 337.0 | 12,532 | agent | ✅ |

| [nexu-io/opengame](https://github.com/nexu-io/opengame) | 335.6 | — | 335.6 | 72.0 | 7,048 | agent | ✅ |

| [dataelement/dsh-desktop](https://github.com/dataelement/dsh-desktop) | 326.0 | — | 162.3 | 326.0 | 20,291 | agent | ✅ |

| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 306.9 | — | 306.9 | 43.0 | 7,672 | agent | ✅ |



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
