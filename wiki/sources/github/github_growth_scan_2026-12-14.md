---
title: GITHUB GROWTH SCAN 2026-12-14
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-14
---


# GitHub 增长扫描报告（2026-12-14）


> **生成时间**：2026-12-14 01:35 CST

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

| 基线快照仓库数 | 304 → 305 |


## 二、各分类阈值

| 分类 | 最低 ⭐/天 | 最低总 stars | 单次上限 |
|:---|---:|---:|---:|

| 🤖 Agent | 25.0 | 500 | 8 |

| 📊 Data Agent | 8.0 | 200 | 8 |

| 🧑‍💼 Personal Agent | 8.0 | 200 | 8 |

| 📚 学习手册 / Handbook | 12.0 | 300 | 8 |

| 🔥 通用爆发线 | 300.0 | — | — |


## 三、本次命中（自动订阅）


### 📊 Data Agent（3）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [ray-r-ren/agent-apprenticeship](https://github.com/ray-r-ren/agent-apprenticeship) | **8.8** | 1,565 | 177天 | Python | 📊 Data Agent 8.8/天 | The living ecosystem where AI agents complete tasks through workflow loops, improve throug |

| [kukemc/bili-cli](https://github.com/kukemc/bili-cli) | **8.2** | 442 | 54天 | Python | 📊 Data Agent 8.2/天 | 为 AI Agent 设计的哔哩哔哩命令行工具：扫码登录、看视频、评论、私信、发动态、投稿，全部 JSON 输出 |

| [zzhahn/a_stock_level2_data](https://github.com/zzhahn/a_stock_level2_data) | **8.0** | 503 | 76天 | — | 📊 Data Agent 8.0/天 | A股level2行情数据接口 level2行情 level2数据 level2接口 level2实时行情 L2实时行情 level2实时 L2实时 实时level2 实时L2 实时 |



### 🧑‍💼 Personal Agent（4）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [nikships/muse-cli](https://github.com/nikships/muse-cli) | **20.0** | 209 | 91天 | Python | 🧑‍💼 Personal Agent 20.0/天 | CLI for your personal muse.ai AI agent: chat, side chats, feed, goals, ideas, and sessions |

| [Crokily/pi-durable-bot](https://github.com/Crokily/pi-durable-bot) | **19.0** | 447 | 46天 | TypeScript | 🧑‍💼 Personal Agent 19.0/天 | The open-source Grok Bot, without the app. The full personal agent, right inside the chat  |

| [GHSaiMo/antigravity-mobile](https://github.com/GHSaiMo/antigravity-mobile) | **9.0** | 218 | 95天 | Go | 🧑‍💼 Personal Agent 9.0/天 | Multigravity — Open-source (MIT) native iOS & Android mobile companion for Google Antigrav |

| [pinganbbOvO/ai-companion-kit](https://github.com/pinganbbOvO/ai-companion-kit) | **8.8** | 579 | 66天 | JavaScript | 🧑‍💼 Personal Agent 8.8/天 | 给你的 AI 一副身体，和一点人味 —— 会记事、会看场合的 QQ 陪聊 + 能控制安卓手机的 MCP |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 3750.5 | — | 2283.8 | 3750.5 | 22,838 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1332.2 | — | 1150.0 | 1332.2 | 211,597 | agent | ✅ |

| [51bodila/awesome-chatgpt-trading](https://github.com/51bodila/awesome-chatgpt-trading) | 971.0 | — | 971.0 | 228.0 | 971 | handbook | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 755.1 | — | 487.8 | 755.1 | 86,822 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 597.2 | — | 597.2 | 261.0 | 48,374 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 592.2 | — | 592.2 | 15.0 | 25,463 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 475.8 | — | 475.8 | 98.0 | 31,402 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 464.8 | — | 464.8 | 128.0 | 18,593 | agent | ✅ |

| [nexu-io/opengame](https://github.com/nexu-io/opengame) | 378.9 | — | 378.9 | 55.0 | 6,820 | agent | ✅ |

| [Hithink-Tech-Org/Financial-API](https://github.com/Hithink-Tech-Org/Financial-API) | 362.0 | — | 29.3 | 362.0 | 5,480 | data_agent | ✅ |

| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | 341.0 | — | 80.4 | 341.0 | 11,905 | agent | ✅ |

| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 338.5 | — | 338.5 | 112.0 | 7,447 | agent | ✅ |

| [arjun988/blender-skills](https://github.com/arjun988/blender-skills) | 313.0 | — | 45.9 | 313.0 | 7,392 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 311.6 | — | 311.6 | 142.0 | 17,761 | agent/handbook | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 296.9 | — | 296.9 | 106.0 | 27,019 | agent | ✅ |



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
