---
title: GITHUB GROWTH SCAN 2026-12-11
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-11
---


# GitHub 增长扫描报告（2026-12-11）


> **生成时间**：2026-12-11 01:35 CST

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

| 命中增长阈值 | 4 |
| 本次自动订阅 | **4** |

| 现有订阅总数 | 155 → 159 |

| 基线快照仓库数 | 294 → 298 |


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

| [nexu-io/opengame](https://github.com/nexu-io/opengame) | **438.8** | 6,582 | 15天 | TypeScript | 爆发 438.8/天 · 🤖 Agent 438.8/天 | The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding a |

| [DevnorsAI/devnors-data-mcp](https://github.com/DevnorsAI/devnors-data-mcp) | **9.0** | 912 | 139天 | Python | 📊 Data Agent 9.0/天 | Devnors Data - MCP Server: MCP,Model Context Protocol,Claude,Cursor,WorkBuddy,接口,数据API,裁判文 |



### 📊 Data Agent（2）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [DevnorsAI/devnors-data-mcp](https://github.com/DevnorsAI/devnors-data-mcp) | **9.0** | 912 | 139天 | Python | 📊 Data Agent 9.0/天 | Devnors Data - MCP Server: MCP,Model Context Protocol,Claude,Cursor,WorkBuddy,接口,数据API,裁判文 |

| [Future-Proof-DS/interactive-ai-ml-tools](https://github.com/Future-Proof-DS/interactive-ai-ml-tools) | **8.1** | 307 | 38天 | — | 📊 Data Agent 8.1/天 | Free interactive tools for data scientists to learn MLOps, ML system design and agentic an |



### 🧑‍💼 Personal Agent（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [aicodedecode/awesome-muse-skills](https://github.com/aicodedecode/awesome-muse-skills) | **40.0** | 304 | 75天 | Python | 📚 学习手册 / Handbook 40.0/天 · 🧑‍💼 Personal Agent 40.0/天 | A community catalog of 2,384 agent skills for Meta's Muse personal assistant — curated, sa |



### 📚 学习手册 / Handbook（2）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [aicodedecode/awesome-muse-skills](https://github.com/aicodedecode/awesome-muse-skills) | **40.0** | 304 | 75天 | Python | 📚 学习手册 / Handbook 40.0/天 · 🧑‍💼 Personal Agent 40.0/天 | A community catalog of 2,384 agent skills for Meta's Muse personal assistant — curated, sa |

| [Future-Proof-DS/interactive-ai-ml-tools](https://github.com/Future-Proof-DS/interactive-ai-ml-tools) | **8.1** | 307 | 38天 | — | 📊 Data Agent 8.1/天 | Free interactive tools for data scientists to learn MLOps, ML system design and agentic an |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 2438.3 | — | 2438.3 | 1766.8 | 17,068 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1151.3 | — | 1151.3 | 644.9 | 208,391 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 634.7 | — | 634.7 | 39.0 | 25,389 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 610.0 | — | 610.0 | 365.0 | 47,577 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 571.9 | — | 480.7 | 571.9 | 84,115 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 493.4 | — | 493.4 | 110.0 | 31,083 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 491.9 | — | 491.9 | 145.0 | 18,199 | agent | ✅ |

| [nexu-io/opengame](https://github.com/nexu-io/opengame) | 438.8 | — | 438.8 | n/a | 6,582 | agent | — |

| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | 409.0 | — | 75.0 | 409.0 | 10,880 | agent | ✅ |

| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 379.2 | — | 379.2 | 69.0 | 7,205 | agent | ✅ |

| [nightly-labs/openbot](https://github.com/nightly-labs/openbot) | 344.0 | — | 134.3 | 344.0 | 15,987 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 320.8 | — | 320.8 | 264.0 | 17,321 | agent/handbook | ✅ |

| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 305.0 | — | 160.2 | 305.0 | 15,696 | agent | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 301.7 | — | 301.7 | 180.0 | 26,548 | agent | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 297.5 | — | 297.5 | 31.0 | 24,986 | agent | ✅ |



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
