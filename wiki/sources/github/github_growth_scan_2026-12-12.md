---
title: GITHUB GROWTH SCAN 2026-12-12
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-12
---


# GitHub 增长扫描报告（2026-12-12）


> **生成时间**：2026-12-12 01:37 CST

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

| 基线快照仓库数 | 298 → 301 |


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

| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | **99.5** | 5,674 | 57天 | Python | 🤖 Agent 99.5/天 | Professional Blender 5.3 workflows as Agent Skills for Claude Code, Codex, Gemini CLI, Cop |



### 🧑‍💼 Personal Agent（3）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [hi-harness/hi-harness](https://github.com/hi-harness/hi-harness) | **25.5** | 280 | 11天 | TypeScript | 🧑‍💼 Personal Agent 25.5/天 | Turn Codex, Pi, or OpenClaw into a personal agent that remembers the plan and follows up f |

| [GHSaiMo/antigravity-mobile](https://github.com/GHSaiMo/antigravity-mobile) | **11.0** | 200 | 93天 | Go | 🧑‍💼 Personal Agent 11.0/天 | Multigravity — Open-source (MIT) native iOS & Android mobile companion for Google Antigrav |

| [moonoops/Droy](https://github.com/moonoops/Droy) | **8.0** | 361 | 45天 | Java | 🧑‍💼 Personal Agent 8.0/天 | An Android AI Agent built on DeepSeek Harness, with Android Use tools, voice and a cat com |



### 📚 学习手册 / Handbook（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [bohr109/cs329z-learning-notes](https://github.com/bohr109/cs329z-learning-notes) | **133.7** | 544 | 77天 | JavaScript | 📚 学习手册 / Handbook 133.7/天 | Unofficial community study wiki for Stanford's CS 329Z: lecture guides, field notes, and s |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 2283.8 | — | 2283.8 | 1199.4 | 18,270 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1149.0 | — | 1149.0 | 723.4 | 209,116 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 704.5 | 453 | 481.9 | 704.5 | 84,821 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 620.0 | — | 620.0 | 28.9 | 25,418 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 606.2 | — | 606.2 | 308.3 | 47,886 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 487.6 | — | 487.6 | 125.7 | 31,209 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 481.9 | — | 481.9 | 114.7 | 18,314 | agent | ✅ |

| [nexu-io/opengame](https://github.com/nexu-io/opengame) | 418.6 | — | 418.6 | 115.7 | 6,698 | agent | ✅ |

| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 363.3 | — | 363.3 | 60.9 | 7,266 | agent | ✅ |

| [genspark-ai/genoffice](https://github.com/genspark-ai/genoffice) | 360.2 | — | 108.4 | 360.2 | 14,413 | agent | ✅ |

| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | 356.2 | — | 86.3 | 356.2 | 14,674 | agent/handbook | ✅ |

| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | 338.3 | — | 76.8 | 338.3 | 11,219 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 318.0 | — | 318.0 | 167.6 | 17,489 | agent/handbook | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 300.7 | — | 300.7 | 217.5 | 26,766 | agent | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 294.2 | — | 294.2 | 19.0 | 25,005 | agent | ✅ |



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
