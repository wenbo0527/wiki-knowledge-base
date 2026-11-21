---
title: GITHUB GROWTH SCAN 2026-11-22
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-11-22
---


# GitHub 增长扫描报告（2026-11-22）


> **生成时间**：2026-11-22 01:33 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 235 |
| 有效候选（去噪后）| 233 |

| 命中增长阈值 | 18 |
| 本次自动订阅 | **9** |

| 现有订阅总数 | 133 → 142 |

| 基线快照仓库数 | 247 → 249 |


## 二、各分类阈值

| 分类 | 最低 ⭐/天 | 最低总 stars | 单次上限 |
|:---|---:|---:|---:|

| 🤖 Agent | 25.0 | 500 | 8 |

| 📊 Data Agent | 8.0 | 200 | 8 |

| 🧑‍💼 Personal Agent | 8.0 | 200 | 8 |

| 📚 学习手册 / Handbook | 12.0 | 300 | 8 |

| 🔥 通用爆发线 | 300.0 | — | — |


## 三、本次命中（自动订阅）


### 🤖 Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [Tencent/LoopForge](https://github.com/Tencent/LoopForge) | **237.0** | 5,480 | 116天 | Go | 🤖 Agent 237.0/天 | Self-hosted workflows for coding-agent delivery. Orchestrate CodeBuddy, Codex and Claude C |

| [cranebeaker/coop-anything](https://github.com/cranebeaker/coop-anything) | **60.7** | 2,185 | 36天 | Python | 🤖 Agent 60.7/天 · 📚 学习手册 / Handbook 60.7/天 | Co-op Anything: point your AI agent at any single-player game and play it with friends (on |

| [cloudflare/computer](https://github.com/cloudflare/computer) | **58.8** | 9,945 | 169天 | TypeScript | 🤖 Agent 58.8/天 | Give your agent a computer 👾 |

| [nateherkai/scroll-craft](https://github.com/nateherkai/scroll-craft) | **58.4** | 5,316 | 91天 | JavaScript | 🤖 Agent 58.4/天 | An agent skill for building premium, immersive, scroll-driven websites. Works with Codex,  |

| [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) | **54.8** | 6,792 | 124天 | Python | 🤖 Agent 54.8/天 | ASD-STE100 Simplified Technical English rules, repurposed as a Claude Code skill for rewri |

| [larashero3-dotcom/lieflat-charts](https://github.com/larashero3-dotcom/lieflat-charts) | **54.4** | 6,957 | 128天 | HTML | 🤖 Agent 54.4/天 · 📊 Data Agent 54.4/天 | Data visualization Skill for AI Agents, turning data into polished, interactive HTML chart |

| [internet-court/internet-court-skill](https://github.com/internet-court/internet-court-skill) | **45.4** | 7,166 | 158天 | TypeScript | 🤖 Agent 45.4/天 | The trust layer for agent-to-agent commerce — natural-language mandates, ERC-7710 delegate |

| [aipoch/open-science](https://github.com/aipoch/open-science) | **39.4** | 5,557 | 141天 | TypeScript | 🤖 Agent 39.4/天 | The open-source AI research workbench for scientific research and agent workflows. Local-f |



### 📊 Data Agent（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [larashero3-dotcom/lieflat-charts](https://github.com/larashero3-dotcom/lieflat-charts) | **54.4** | 6,957 | 128天 | HTML | 🤖 Agent 54.4/天 · 📊 Data Agent 54.4/天 | Data visualization Skill for AI Agents, turning data into polished, interactive HTML chart |



### 🧑‍💼 Personal Agent（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [xyc999-ai/go-bot](https://github.com/xyc999-ai/go-bot) | **42.2** | 211 | 5天 | Go | 🧑‍💼 Personal Agent 42.2/天 | Go implementation of DeepSeek Harness and self-hosted personal agent. |



### 📚 学习手册 / Handbook（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [cranebeaker/coop-anything](https://github.com/cranebeaker/coop-anything) | **60.7** | 2,185 | 36天 | Python | 🤖 Agent 60.7/天 · 📚 学习手册 / Handbook 60.7/天 | Co-op Anything: point your AI agent at any single-player game and play it with friends (on |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1211.0 | — | 1211.0 | 747.0 | 196,176 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 1149.9 | — | 1149.9 | 79.0 | 24,147 | agent | ✅ |

| [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) | 680.0 | — | 19.2 | 680.0 | 3,223 | data_agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 673.7 | — | 673.7 | 260.0 | 39,750 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 648.2 | — | 648.2 | 139.0 | 28,521 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 584.7 | — | 584.7 | 123.0 | 10,525 | agent | ✅ |

| [simplexai-labs/linger](https://github.com/simplexai-labs/linger) | 534.0 | — | 298.2 | 534.0 | 3,280 | personal_agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 490.9 | — | 490.9 | 397.0 | 76,577 | agent | ✅ |

| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 460.0 | — | 116.1 | 460.0 | 9,174 | agent | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 380.0 | — | 380.0 | 7.0 | 24,700 | agent | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 316.9 | — | 316.9 | 236.0 | 21,869 | agent | ✅ |

| [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) | 312.0 | — | 114.3 | 312.0 | 7,890 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 311.0 | — | 311.0 | 206.0 | 10,885 | agent/handbook | ✅ |

| [Appllama/appllama-skills](https://github.com/Appllama/appllama-skills) | 285.0 | — | 56.0 | 285.0 | 5,599 | agent | ✅ |

| [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | 271.4 | — | 271.4 | 87.0 | 30,945 | agent | ✅ |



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
