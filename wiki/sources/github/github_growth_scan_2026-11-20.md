---
title: GITHUB GROWTH SCAN 2026-11-20
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-11-20
---


# GitHub 增长扫描报告（2026-11-20）


> **生成时间**：2026-11-20 09:31 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 235 |
| 有效候选（去噪后）| 232 |

| 命中增长阈值 | 33 |
| 本次自动订阅 | **8** |

| 现有订阅总数 | 117 → 125 |

| 基线快照仓库数 | 240 → 240 |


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

| [XiaomiMiMo/MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code) | **85.2** | 13,795 | 162天 | TypeScript | 🤖 Agent 85.2/天 | MiMo Code: Where Models and Agents Co-Evolve |

| [trailhq/Trail-Code](https://github.com/trailhq/Trail-Code) | **81.6** | 11,348 | 139天 | TypeScript | 🤖 Agent 81.6/天 | One shared memory for every coding agent on your team. Claude Code, Cursor and Codex get a |

| [cobusgreyling/loop-engineering](https://github.com/cobusgreyling/loop-engineering) | **72.4** | 11,808 | 163天 | TypeScript | 🤖 Agent 72.4/天 | Practical patterns, starters & CLI tools for loop engineering with AI coding agents. Desig |

| [s1dashu/ip-as-logo-skill](https://github.com/s1dashu/ip-as-logo-skill) | **71.4** | 6,644 | 93天 | — | 🤖 Agent 71.4/天 | A compact Agent Skill for highly simplified, rounded, subtly neo-skeuomorphic IP mascot lo |

| [omnigent-ai/omnigent](https://github.com/omnigent-ai/omnigent) | **71.1** | 11,443 | 161天 | Python | 🤖 Agent 71.1/天 | Omnigent is an open-source AI agent framework and meta-harness: orchestrate Claude Code, C |

| [Tencent/BrowserSkill](https://github.com/Tencent/BrowserSkill) | **70.6** | 10,591 | 150天 | TypeScript | 🤖 Agent 70.6/天 | Let AI agents use your real, logged-in browser without interrupting your work. CLI + exten |

| [tigerless-labs/autoharness](https://github.com/tigerless-labs/autoharness) | **68.7** | 11,191 | 163天 | Python | 🤖 Agent 68.7/天 | Building the self-learning layer next-gen agents will ship with, learning skills from real |

| [chuspeeism/dashi-ppt-skill](https://github.com/chuspeeism/dashi-ppt-skill) | **67.0** | 10,858 | 162天 | JavaScript | 🤖 Agent 67.0/天 | An AI-agent skill that generates browser-editable presentations from multiple visual theme |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 1260.9 | — | 1260.9 | 0.0 | 23,958 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1210.3 | — | 1210.3 | 2.0 | 194,865 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 685.5 | — | 685.5 | 0.0 | 39,073 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 672.7 | — | 672.7 | 4.0 | 28,254 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 643.4 | — | 643.4 | 0.0 | 10,295 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 492.5 | — | 492.5 | 4.0 | 75,852 | agent | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 385.6 | — | 385.6 | 0.0 | 24,678 | agent | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 320.2 | — | 320.2 | 0.0 | 21,451 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 308.7 | — | 308.7 | 2.0 | 10,495 | agent/handbook | ✅ |

| [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | 272.1 | — | 272.1 | 2.0 | 30,750 | agent | ✅ |

| [qybaihe/bla](https://github.com/qybaihe/bla) | 248.5 | — | 248.5 | 0.0 | 6,213 | agent | ✅ |

| [lexmount/moli](https://github.com/lexmount/moli) | 238.5 | — | 238.5 | 0.0 | 24,092 | agent | ✅ |

| [xai-org/grok-build](https://github.com/xai-org/grok-build) | 217.2 | — | 217.2 | 0.0 | 27,806 | agent | ✅ |

| [Jakeschincariol/replica-skill](https://github.com/Jakeschincariol/replica-skill) | 212.9 | — | 212.9 | 0.0 | 10,007 | agent | ✅ |

| [microsoft/TokenEconomizer](https://github.com/microsoft/TokenEconomizer) | 210.1 | — | 210.1 | 0.0 | 7,775 | agent | ✅ |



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
