---
title: GITHUB GROWTH SCAN 2026-12-06
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-06
---


# GitHub 增长扫描报告（2026-12-06）


> **生成时间**：2026-12-06 01:35 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 246 |
| 有效候选（去噪后）| 245 |

| 命中增长阈值 | 10 |
| 本次自动订阅 | **10** |

| 现有订阅总数 | 155 → 165 |

| 基线快照仓库数 | 280 → 285 |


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

| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | **36.1** | 5,049 | 140天 | Python | 🤖 Agent 36.1/天 | Agent skill: design any process, idea, or problem into an ICM workspace (folder structure  |

| [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | **34.5** | 6,391 | 185天 | Python | 🤖 Agent 34.5/天 | ⚚ The coding agent with AI coworkers wired into you |



### 📊 Data Agent（3）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [zzhahn/a_stock_level2_data](https://github.com/zzhahn/a_stock_level2_data) | **13.0** | 451 | 68天 | — | 📊 Data Agent 13.0/天 | A股level2行情数据接口 level2行情 level2数据 level2接口 level2实时行情 L2实时行情 level2实时 L2实时 实时level2 实时L2 实时 |

| [ray-r-ren/agent-apprenticeship](https://github.com/ray-r-ren/agent-apprenticeship) | **9.3** | 1,565 | 169天 | Python | 📊 Data Agent 9.3/天 | The living ecosystem where AI agents complete tasks through workflow loops, improve throug |

| [cporter202/stock-market-signal-automation](https://github.com/cporter202/stock-market-signal-automation) | **9.0** | 400 | 175天 | — | 📊 Data Agent 9.0/天 | Build your own data-driven market edge with swing-trade signal webhooks, dashboards, alert |



### 🧑‍💼 Personal Agent（5）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [moonoops/Droy](https://github.com/moonoops/Droy) | **9.1** | 356 | 39天 | Java | 🧑‍💼 Personal Agent 9.1/天 | An Android AI Agent built on DeepSeek Harness, with Android Use tools, voice and a cat com |

| [earayu/Mingle](https://github.com/earayu/Mingle) | **9.1** | 219 | 24天 | TypeScript | 🧑‍💼 Personal Agent 9.1/天 | Bring your agent companion into the chat apps you already use. Runs on your machine, no se |

| [Crokily/pi-durable-bot](https://github.com/Crokily/pi-durable-bot) | **8.9** | 337 | 38天 | TypeScript | 🧑‍💼 Personal Agent 8.9/天 | The open-source Grok Bot, without the app. The full personal agent, right inside the chat  |

| [mariagorskikh/open-instinct](https://github.com/mariagorskikh/open-instinct) | **8.3** | 515 | 62天 | TypeScript | 🧑‍💼 Personal Agent 8.3/天 | Open Instinct: an open-source Instinct. A personal agent you text on iMessage, with its ow |

| [SouravBeraAkaSpeed/xiryn](https://github.com/SouravBeraAkaSpeed/xiryn) | **8.1** | 447 | 55天 | TypeScript | 🧑‍💼 Personal Agent 8.1/天 | Xiryn — the open-source personal agent. Does everything Muse, Grok Bot and Dots do, on you |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [wrong-nebula/forma](https://github.com/wrong-nebula/forma) | 4611.5 | — | 4611.5 | 1993.8 | 9,223 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1166.4 | — | 1166.4 | 534.0 | 205,283 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 719.2 | — | 719.2 | 30.0 | 25,173 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 644.9 | — | 513.6 | 644.9 | 16,434 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 629.7 | — | 629.7 | 265.0 | 45,966 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 526.0 | — | 526.0 | 102.0 | 30,507 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 485.3 | — | 485.3 | 215.0 | 82,493 | agent | ✅ |

| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 473.0 | — | 473.0 | 238.0 | 6,622 | agent | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 319.0 | — | 303.7 | 319.0 | 25,209 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 317.1 | — | 317.1 | 216.0 | 15,536 | agent/handbook | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 314.7 | — | 314.7 | 10.0 | 24,865 | agent | ✅ |

| [nightly-labs/openbot](https://github.com/nightly-labs/openbot) | 271.0 | — | 127.3 | 271.0 | 14,517 | agent | ✅ |

| [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | 253.8 | — | 253.8 | 82.0 | 32,483 | agent | ✅ |

| [simplexai-labs/linger](https://github.com/simplexai-labs/linger) | 247.0 | — | 247.0 | 87.0 | 6,174 | personal_agent | ✅ |

| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 235.0 | — | 155.4 | 235.0 | 14,450 | agent | ✅ |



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
