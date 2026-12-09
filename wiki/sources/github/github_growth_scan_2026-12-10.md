---
title: GITHUB GROWTH SCAN 2026-12-10
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-10
---


# GitHub 增长扫描报告（2026-12-10）


> **生成时间**：2026-12-10 01:35 CST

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

| 命中增长阈值 | 5 |
| 本次自动订阅 | **5** |

| 现有订阅总数 | 155 → 160 |

| 基线快照仓库数 | 293 → 294 |


## 二、各分类阈值

| 分类 | 最低 ⭐/天 | 最低总 stars | 单次上限 |
|:---|---:|---:|---:|

| 🤖 Agent | 25.0 | 500 | 8 |

| 📊 Data Agent | 8.0 | 200 | 8 |

| 🧑‍💼 Personal Agent | 8.0 | 200 | 8 |

| 📚 学习手册 / Handbook | 12.0 | 300 | 8 |

| 🔥 通用爆发线 | 300.0 | — | — |


## 三、本次命中（自动订阅）


### 📊 Data Agent（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [DevnorsAI/devnors-data-python](https://github.com/DevnorsAI/devnors-data-python) | **8.0** | 979 | 138天 | Python | 📊 Data Agent 8.0/天 | Devnors Data - Python SDK: 接口,数据API,裁判文书,Legal Case,法律法规,法条,Law Article,企业工商,Company Regis |



### 🧑‍💼 Personal Agent（4）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [wudilyy999/owndesk](https://github.com/wudilyy999/owndesk) | **42.0** | 342 | 40天 | TypeScript | 🧑‍💼 Personal Agent 42.0/天 | Self-hosted personal computer agent with a live desktop, human handoff and reusable manual |

| [2SinceJuly/SkyDot](https://github.com/2SinceJuly/SkyDot) | **12.6** | 366 | 29天 | TypeScript | 🧑‍💼 Personal Agent 12.6/天 | SkyDot: self-hosted personal AI assistant and team workbench |

| [abacusai/abacusai-bot](https://github.com/abacusai/abacusai-bot) | **12.0** | 668 | 89天 | TypeScript | 🧑‍💼 Personal Agent 12.0/天 | 100% free, open-source personal agents for your messaging apps, tools, and services |

| [earayu/Mingle](https://github.com/earayu/Mingle) | **8.1** | 228 | 28天 | TypeScript | 🧑‍💼 Personal Agent 8.1/天 | Bring your agent companion into the chat apps you already use. Runs on your machine, no se |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 2550.2 | — | 2550.2 | 1634.4 | 15,301 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1154.1 | — | 1154.1 | 626.2 | 207,746 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 650.0 | — | 650.0 | 36.0 | 25,350 | agent | ✅ |

| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | 643.2 | — | 72.7 | 643.2 | 10,471 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 613.1 | — | 613.1 | 309.1 | 47,212 | agent | ✅ |

| [xerj-org/xerj](https://github.com/xerj-org/xerj) | 573.1 | — | 164.8 | 573.1 | 26,694 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 501.5 | — | 501.5 | 285.1 | 18,054 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 499.6 | — | 499.6 | 126.0 | 30,973 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 480.1 | — | 480.1 | 234.1 | 83,543 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 412.1 | — | 321.8 | 412.1 | 17,057 | agent/handbook | ✅ |

| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 396.4 | — | 396.4 | 101.0 | 7,136 | agent | ✅ |

| [dataelement/dsh-desktop](https://github.com/dataelement/dsh-desktop) | 330.1 | — | 170.2 | 330.1 | 20,089 | agent | ✅ |

| [nightly-labs/openbot](https://github.com/nightly-labs/openbot) | 310.1 | — | 132.6 | 310.1 | 15,643 | agent | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 303.1 | — | 303.1 | 224.1 | 26,368 | agent | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 300.7 | — | 300.7 | 49.0 | 24,955 | agent | ✅ |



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
