---
title: GITHUB GROWTH SCAN 2026-11-28
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-11-28
---


# GitHub 增长扫描报告（2026-11-28）


> **生成时间**：2026-11-28 01:34 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 238 |
| 有效候选（去噪后）| 237 |

| 命中增长阈值 | 3 |
| 本次自动订阅 | **3** |

| 现有订阅总数 | 155 → 158 |

| 基线快照仓库数 | 262 → 263 |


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

| [Zaneris/passenger](https://github.com/Zaneris/passenger) | **43.0** | 884 | 46天 | C# | 🤖 Agent 43.0/天 | An open-source IDE for C# and .NET, built with Avalonia, for Windows, macOS and Linux: a R |



### 📊 Data Agent（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [DevnorsAI/devnors-data-python](https://github.com/DevnorsAI/devnors-data-python) | **9.0** | 910 | 126天 | Python | 📊 Data Agent 9.0/天 | Devnors Data - Python SDK: 接口,数据API,裁判文书,Legal Case,法律法规,法条,Law Article,企业工商,Company Regis |



### 🧑‍💼 Personal Agent（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [qybaihe/botark](https://github.com/qybaihe/botark) | **8.4** | 201 | 24天 | TypeScript | 🧑‍💼 Personal Agent 8.4/天 | All your personal AI agents (Grok Bot, ChatGPT Dot, Meta Muse, Hark & Hermes) in one nativ |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1189.9 | — | 1189.9 | 668.9 | 199,899 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 916.0 | — | 916.0 | 70.0 | 24,731 | agent | ✅ |

| [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) | 748.8 | — | 43.9 | 748.8 | 7,644 | agent/data_agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 653.3 | — | 653.3 | 496.9 | 42,464 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 589.8 | — | 589.8 | 144.0 | 29,492 | agent | ✅ |

| [nightly-labs/openbot](https://github.com/nightly-labs/openbot) | 540.9 | — | 110.3 | 540.9 | 11,689 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 501.1 | — | 501.1 | 91.0 | 12,027 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 488.7 | — | 488.7 | 452.9 | 79,162 | agent | ✅ |

| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 384.9 | — | 139.0 | 384.9 | 11,814 | agent | ✅ |

| [xerj-org/xerj](https://github.com/xerj-org/xerj) | 377.9 | — | 146.5 | 377.9 | 21,978 | agent | ✅ |

| [n8n-io/nod](https://github.com/n8n-io/nod) | 357.9 | — | 67.2 | 357.9 | 4,231 | personal_agent | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 348.9 | — | 348.9 | 15.0 | 24,775 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 315.2 | — | 315.2 | 311.9 | 12,925 | agent/handbook | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 311.0 | — | 311.0 | 148.0 | 23,324 | agent | ✅ |

| [simplexai-labs/linger](https://github.com/simplexai-labs/linger) | 298.5 | — | 298.5 | 256.9 | 5,074 | personal_agent | ✅ |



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
