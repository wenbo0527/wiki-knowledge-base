---
title: GITHUB GROWTH SCAN 2026-11-21
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-11-21
---


# GitHub 增长扫描报告（2026-11-21）


> **生成时间**：2026-11-21 01:34 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 236 |
| 有效候选（去噪后）| 233 |

| 命中增长阈值 | 26 |
| 本次自动订阅 | **8** |

| 现有订阅总数 | 125 → 133 |

| 基线快照仓库数 | 240 → 247 |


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

| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | **121.3** | 9,665 | 149天 | Python | 🤖 Agent 121.3/天 · 📚 学习手册 / Handbook 121.3/天 | Make games with your AI coding agent: 79 game-dev skills and a router for Godot, Unity, Un |

| [Appllama/appllama-skills](https://github.com/Appllama/appllama-skills) | **118.3** | 5,314 | 99天 | — | 🤖 Agent 118.3/天 | A builder, not just a researcher. Agent skills that turn top-grossing app patterns into na |

| [alphaXiv/OpenResearch](https://github.com/alphaXiv/OpenResearch) | **109.3** | 8,321 | 166天 | Rust | 🤖 Agent 109.3/天 | Turn your coding agents into research agents |

| [arjun988/blender-skills](https://github.com/arjun988/blender-skills) | **100.3** | 4,467 | 138天 | TypeScript | 🤖 Agent 100.3/天 | 94 specialist Blender skills for Cursor, Claude Code, Kiro & Codex -> MCP-powered producti |

| [ScrapeCreators/social-media-research-skills](https://github.com/ScrapeCreators/social-media-research-skills) | **85.3** | 6,842 | 166天 | Python | 🤖 Agent 85.3/天 | AI agent skills for social media research. Outlier posts, comment mining, competitor teard |

| [zenstory-ai/drama-skills](https://github.com/zenstory-ai/drama-skills) | **68.9** | 4,566 | 127天 | Python | 🤖 Agent 68.9/天 | AI 短剧与漫剧制作 Agent 技能包：小说改剧本、视觉设定、分镜、生图/生视频提示词与剪辑成片，适配 Claude Code / Codex 等 ｜ Agent skills  |

| [kaomei/stickman-video-director](https://github.com/kaomei/stickman-video-director) | **65.9** | 7,181 | 109天 | JavaScript | 🤖 Agent 65.9/天 | AI Agent Skill (Claude Code, Codex & more): Turn any script into animated stickman videos  |

| [eternityspring/shuohao-skills](https://github.com/eternityspring/shuohao-skills) | **64.9** | 6,882 | 106天 | JavaScript | 🤖 Agent 64.9/天 | AI 短剧制作的 skill 集合：拆角色、排大纲、出场景与道具设定、写剧本、切分镜 \| Agent skills for AI short-drama production — |



### 📚 学习手册 / Handbook（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | **121.3** | 9,665 | 149天 | Python | 🤖 Agent 121.3/天 · 📚 学习手册 / Handbook 121.3/天 | Make games with your AI coding agent: 79 game-dev skills and a router for Godot, Unity, Un |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [simplexai-labs/linger](https://github.com/simplexai-labs/linger) | 1751.9 | — | 274.6 | 1751.9 | 2,746 | personal_agent | ✅ |

| [xerj-org/xerj](https://github.com/xerj-org/xerj) | 1551.3 | — | 133.2 | 1551.3 | 19,051 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1213.8 | — | 1213.8 | 844.5 | 195,429 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 1203.4 | — | 1203.4 | 164.7 | 24,068 | agent | ✅ |

| [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) | 1019.7 | — | 15.2 | 1019.7 | 2,543 | data_agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 680.9 | — | 680.9 | 624.4 | 39,490 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 660.0 | — | 660.0 | 191.7 | 28,382 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 611.9 | — | 611.9 | 160.2 | 10,402 | agent | ✅ |

| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 513.6 | — | 111.7 | 513.6 | 8,714 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 491.5 | — | 491.5 | 491.1 | 76,180 | agent | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 385.8 | — | 385.8 | 22.5 | 24,693 | agent | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 318.1 | — | 318.1 | 272.5 | 21,633 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 314.1 | — | 314.1 | 275.5 | 10,679 | agent/handbook | ✅ |

| [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) | 311.5 | — | 111.4 | 311.5 | 7,578 | agent | ✅ |

| [dataelement/dsh-desktop](https://github.com/dataelement/dsh-desktop) | 308.5 | — | 204.7 | 308.5 | 20,265 | agent | ✅ |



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
