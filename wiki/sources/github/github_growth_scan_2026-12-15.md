---
title: GITHUB GROWTH SCAN 2026-12-15
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-15
---


# GitHub 增长扫描报告（2026-12-15）


> **生成时间**：2026-12-15 01:36 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 245 |
| 有效候选（去噪后）| 245 |

| 命中增长阈值 | 8 |
| 本次自动订阅 | **8** |

| 现有订阅总数 | 155 → 163 |

| 基线快照仓库数 | 305 → 308 |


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

| [openfilm/openfilm](https://github.com/openfilm/openfilm) | **151.7** | 10,773 | 71天 | JavaScript | 🤖 Agent 151.7/天 | The open source AI video agent: turns any coding agent into a video agent, with editors to |

| [doorlessai/stickman-video-director](https://github.com/doorlessai/stickman-video-director) | **88.2** | 11,733 | 133天 | Python | 🤖 Agent 88.2/天 | AI Agent Skill (Claude Code, Codex & more): Turn any script into animated stickman videos  |



### 📊 Data Agent（5）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [Intelfy-Co/virality-skills](https://github.com/Intelfy-Co/virality-skills) | **136.3** | 409 | 3天 | Python | 📊 Data Agent 136.3/天 | Agent skills for making games people click on, built on Intelfy's free game data API. Firs |

| [ant-intl/BizAgentBench](https://github.com/ant-intl/BizAgentBench) | **51.9** | 252 | 61天 | Python | 📊 Data Agent 51.9/天 | — |

| [bitcloud-ai/Bittune](https://github.com/bitcloud-ai/Bittune) | **11.0** | 654 | 129天 | TypeScript | 📊 Data Agent 11.0/天 | Local-first engineering agent that deploys, benchmarks and tunes vLLM/SGLang inference ser |

| [ray-r-ren/agent-apprenticeship](https://github.com/ray-r-ren/agent-apprenticeship) | **8.8** | 1,565 | 178天 | Python | 📊 Data Agent 8.8/天 | The living ecosystem where AI agents complete tasks through workflow loops, improve throug |

| [kukemc/bili-cli](https://github.com/kukemc/bili-cli) | **8.1** | 444 | 55天 | Python | 📊 Data Agent 8.1/天 | 为 AI Agent 设计的哔哩哔哩命令行工具：扫码登录、看视频、评论、私信、发动态、投稿，全部 JSON 输出 |



### 🧑‍💼 Personal Agent（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [pinganbbOvO/ai-companion-kit](https://github.com/pinganbbOvO/ai-companion-kit) | **8.6** | 579 | 67天 | JavaScript | 🧑‍💼 Personal Agent 8.6/天 | 给你的 AI 一副身体，和一点人味 —— 会记事、会看场合的 QQ 陪聊 + 能控制安卓手机的 MCP |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 2977.7 | — | 2347.3 | 2977.7 | 25,820 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1425.0 | — | 1151.5 | 1425.0 | 213,024 | agent | ✅ |

| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | 750.1 | 750.1 | 82.4 | 372.5 | 12,278 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 734.9 | — | 489.2 | 734.9 | 87,558 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 593.9 | — | 593.9 | 321.5 | 48,696 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 579.4 | — | 579.4 | 31.0 | 25,494 | agent | ✅ |

| [51bodila/awesome-chatgpt-trading](https://github.com/51bodila/awesome-chatgpt-trading) | 518.5 | — | 518.5 | 65.9 | 1,037 | handbook | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 469.8 | — | 469.8 | 75.9 | 31,478 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 460.3 | — | 460.3 | 279.6 | 18,873 | agent | ✅ |

| [nexu-io/opengame](https://github.com/nexu-io/opengame) | 363.1 | — | 363.1 | 78.9 | 6,899 | agent | ✅ |

| [arjun988/blender-skills](https://github.com/arjun988/blender-skills) | 347.5 | — | 47.8 | 347.5 | 7,740 | agent | ✅ |

| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 328.8 | — | 328.8 | 115.8 | 7,563 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 309.3 | — | 309.3 | 176.7 | 17,938 | agent/handbook | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 295.0 | — | 295.0 | 117.8 | 27,137 | agent | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 284.8 | — | 284.8 | 14.0 | 25,059 | agent | ✅ |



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
