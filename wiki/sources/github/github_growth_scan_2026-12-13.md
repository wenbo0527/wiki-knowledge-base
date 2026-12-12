---
title: GITHUB GROWTH SCAN 2026-12-13
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-13
---


# GitHub 增长扫描报告（2026-12-13）


> **生成时间**：2026-12-13 01:35 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 252 |
| 有效候选（去噪后）| 252 |

| 命中增长阈值 | 5 |
| 本次自动订阅 | **5** |

| 现有订阅总数 | 155 → 160 |

| 基线快照仓库数 | 301 → 304 |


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

| [morajabi/poo](https://github.com/morajabi/poo) | **25.6** | 665 | 26天 | Rust | 🤖 Agent 25.6/天 | 💩 Find and safely free the disk space your dev work eats: builds, caches, simulators and a |



### 📊 Data Agent（2）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [NVIDIA-BioNeMo/bionemo-agent-toolkit](https://github.com/NVIDIA-BioNeMo/bionemo-agent-toolkit) | **10.0** | 532 | 172天 | HTML | 📊 Data Agent 10.0/天 | Turn any agent into a life science expert with NVIDIA BioNeMo skills. |

| [kukemc/bili-cli](https://github.com/kukemc/bili-cli) | **8.3** | 442 | 53天 | Python | 📊 Data Agent 8.3/天 | 为 AI Agent 设计的哔哩哔哩命令行工具：扫码登录、看视频、评论、私信、发动态、投稿，全部 JSON 输出 |



### 🧑‍💼 Personal Agent（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [cesaroeduardo/clara-finance](https://github.com/cesaroeduardo/clara-finance) | **9.8** | 286 | 31天 | TypeScript | 🧑‍💼 Personal Agent 9.8/天 | Personal finance project with an agent like grandma. |



### 📚 学习手册 / Handbook（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [51bodila/awesome-chatgpt-trading](https://github.com/51bodila/awesome-chatgpt-trading) | **743.0** | 743 | 1天 | Python | 爆发 743.0/天 · 📚 学习手册 / Handbook 743.0/天 | Two paths in one repo: learn quant trading from zero, or trade now with a team of AI tradi |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 2120.9 | — | 2120.9 | 819.5 | 19,088 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 1248.4 | — | 486.3 | 1248.4 | 86,067 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1151.2 | — | 1149.0 | 1151.2 | 210,265 | agent | ✅ |

| [51bodila/awesome-chatgpt-trading](https://github.com/51bodila/awesome-chatgpt-trading) | 743.0 | — | 743.0 | n/a | 743 | handbook | — |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 605.9 | — | 605.9 | 30.1 | 25,448 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 601.4 | — | 601.4 | 227.4 | 48,113 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 481.6 | — | 481.6 | 95.2 | 31,304 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 473.5 | — | 473.5 | 151.3 | 18,465 | agent | ✅ |

| [nexu-io/opengame](https://github.com/nexu-io/opengame) | 397.9 | — | 397.9 | 67.1 | 6,765 | agent | ✅ |

| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 349.3 | — | 349.3 | 69.1 | 7,335 | agent | ✅ |

| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | 345.7 | — | 78.7 | 345.7 | 11,564 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 314.6 | — | 314.6 | 130.2 | 17,619 | agent/handbook | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 299.0 | — | 299.0 | 147.3 | 26,913 | agent | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 290.9 | — | 290.9 | 13.0 | 25,018 | agent | ✅ |

| [arjun988/blender-skills](https://github.com/arjun988/blender-skills) | 251.5 | — | 44.2 | 251.5 | 7,079 | agent | ✅ |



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
