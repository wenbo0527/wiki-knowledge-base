---
title: GITHUB GROWTH SCAN 2026-12-09
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-09
---


# GitHub 增长扫描报告（2026-12-09）


> **生成时间**：2026-12-09 01:35 CST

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

| 命中增长阈值 | 7 |
| 本次自动订阅 | **7** |

| 现有订阅总数 | 155 → 162 |

| 基线快照仓库数 | 286 → 293 |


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

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | **2733.4** | 13,667 | 5天 | Rust | 爆发 2733.4/天 · 🤖 Agent 2733.4/天 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headles |



### 🧑‍💼 Personal Agent（6）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [Crokily/pi-durable-bot](https://github.com/Crokily/pi-durable-bot) | **27.5** | 395 | 41天 | TypeScript | 🧑‍💼 Personal Agent 27.5/天 | The open-source Grok Bot, without the app. The full personal agent, right inside the chat  |

| [deepnovacore/NovaPersonalAgent](https://github.com/deepnovacore/NovaPersonalAgent) | **12.5** | 264 | 114天 | TypeScript | 🧑‍💼 Personal Agent 12.5/天 | A personal agent that runs everything on your phone/pc. Voice-first and local-first, with  |

| [deemo0666/pallas-agent](https://github.com/deemo0666/pallas-agent) | **11.6** | 266 | 23天 | Swift | 🧑‍💼 Personal Agent 11.6/天 | A personal AI agent with phone calls, app control, and on-device Linux. Hand off tasks acr |

| [moonoops/Droy](https://github.com/moonoops/Droy) | **8.5** | 357 | 42天 | Java | 🧑‍💼 Personal Agent 8.5/天 | An Android AI Agent built on DeepSeek Harness, with Android Use tools, voice and a cat com |

| [earayu/Mingle](https://github.com/earayu/Mingle) | **8.4** | 227 | 27天 | TypeScript | 🧑‍💼 Personal Agent 8.4/天 | Bring your agent companion into the chat apps you already use. Runs on your machine, no se |

| [mariagorskikh/open-instinct](https://github.com/mariagorskikh/open-instinct) | **8.0** | 522 | 65天 | TypeScript | 🧑‍💼 Personal Agent 8.0/天 | Open Instinct: an open-source Instinct. A personal agent you text on iMessage, with its ow |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 2733.4 | — | 2733.4 | n/a | 13,667 | agent | — |

| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | 1431.6 | — | 68.7 | 1431.6 | 9,828 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1157.1 | — | 1157.1 | 649.8 | 207,120 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 666.2 | — | 666.2 | 48.0 | 25,314 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 617.1 | — | 617.1 | 363.4 | 46,903 | agent | ✅ |

| [xerj-org/xerj](https://github.com/xerj-org/xerj) | 519.4 | — | 162.2 | 519.4 | 26,121 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 507.7 | — | 507.7 | 331.9 | 17,769 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 505.7 | — | 505.7 | 118.5 | 30,847 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 481.6 | — | 481.6 | 294.4 | 83,309 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 431.9 | — | 320.1 | 431.9 | 16,645 | agent/handbook | ✅ |

| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 413.8 | — | 413.8 | 125.0 | 7,035 | agent | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 349.4 | — | 304.0 | 349.4 | 26,144 | agent | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 303.7 | — | 303.7 | 16.0 | 24,906 | agent | ✅ |

| [nightly-labs/openbot](https://github.com/nightly-labs/openbot) | 296.9 | — | 131.1 | 296.9 | 15,333 | agent | ✅ |

| [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | 250.6 | — | 250.6 | 121.0 | 32,827 | agent | ✅ |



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
