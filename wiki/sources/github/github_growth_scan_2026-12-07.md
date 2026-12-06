---
title: GITHUB GROWTH SCAN 2026-12-07
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-07
---


# GitHub 增长扫描报告（2026-12-07）


> **生成时间**：2026-12-07 01:33 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 247 |
| 有效候选（去噪后）| 246 |

| 命中增长阈值 | 7 |
| 本次自动订阅 | **7** |

| 现有订阅总数 | 155 → 162 |

| 基线快照仓库数 | 285 → 286 |


## 二、各分类阈值

| 分类 | 最低 ⭐/天 | 最低总 stars | 单次上限 |
|:---|---:|---:|---:|

| 🤖 Agent | 25.0 | 500 | 8 |

| 📊 Data Agent | 8.0 | 200 | 8 |

| 🧑‍💼 Personal Agent | 8.0 | 200 | 8 |

| 📚 学习手册 / Handbook | 12.0 | 300 | 8 |

| 🔥 通用爆发线 | 300.0 | — | — |


## 三、本次命中（自动订阅）


### 🧑‍💼 Personal Agent（7）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [cesaroeduardo/clara-finance](https://github.com/cesaroeduardo/clara-finance) | **9.1** | 227 | 25天 | TypeScript | 🧑‍💼 Personal Agent 9.1/天 | Personal finance project with an agent like grandma. |

| [moonoops/Droy](https://github.com/moonoops/Droy) | **8.9** | 356 | 40天 | Java | 🧑‍💼 Personal Agent 8.9/天 | An Android AI Agent built on DeepSeek Harness, with Android Use tools, voice and a cat com |

| [wanshuiyin/SuperARIS](https://github.com/wanshuiyin/SuperARIS) | **8.8** | 245 | 28天 | Python | 🧑‍💼 Personal Agent 8.8/天 | SuperARIS — Your personal research agent with ARIS (Auto Research In Sleep), powered by a  |

| [earayu/Mingle](https://github.com/earayu/Mingle) | **8.8** | 221 | 25天 | TypeScript | 🧑‍💼 Personal Agent 8.8/天 | Bring your agent companion into the chat apps you already use. Runs on your machine, no se |

| [Crokily/pi-durable-bot](https://github.com/Crokily/pi-durable-bot) | **8.7** | 340 | 39天 | TypeScript | 🧑‍💼 Personal Agent 8.7/天 | The open-source Grok Bot, without the app. The full personal agent, right inside the chat  |

| [mariagorskikh/open-instinct](https://github.com/mariagorskikh/open-instinct) | **8.3** | 520 | 63天 | TypeScript | 🧑‍💼 Personal Agent 8.3/天 | Open Instinct: an open-source Instinct. A personal agent you text on iMessage, with its ow |

| [SouravBeraAkaSpeed/xiryn](https://github.com/SouravBeraAkaSpeed/xiryn) | **8.0** | 447 | 56天 | TypeScript | 🧑‍💼 Personal Agent 8.0/天 | Xiryn — the open-source personal agent. Does everything Muse, Grok Bot and Dots do, on you |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [wrong-nebula/forma](https://github.com/wrong-nebula/forma) | 3648.3 | — | 3648.3 | 1722.5 | 10,945 | agent | ✅ |

| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | 2810 | 2810 | 49.4 | 1915.5 | 6,964 | agent | ✅ |

| [xerj-org/xerj](https://github.com/xerj-org/xerj) | 1182.3 | — | 157.7 | 1182.3 | 25,082 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1162.8 | — | 1162.8 | 537.2 | 205,820 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 700.5 | — | 700.5 | 45.0 | 25,218 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 671.2 | — | 518.3 | 671.2 | 17,105 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 624.0 | — | 624.0 | 210.1 | 46,176 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 518.8 | — | 518.8 | 103.0 | 30,610 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 483.7 | — | 483.7 | 227.1 | 82,720 | agent | ✅ |

| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 452.3 | — | 452.3 | 163.0 | 6,785 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 315.6 | — | 315.6 | 245.1 | 15,781 | agent/handbook | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 310.9 | — | 310.9 | 9.0 | 24,874 | agent | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 302.9 | — | 302.9 | 236.1 | 25,445 | agent | ✅ |

| [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | 252.6 | — | 252.6 | 102.0 | 32,585 | agent | ✅ |

| [simplexai-labs/linger](https://github.com/simplexai-labs/linger) | 241.3 | — | 241.3 | 99.0 | 6,273 | personal_agent | ✅ |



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
