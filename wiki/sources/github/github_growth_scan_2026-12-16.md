---
title: GITHUB GROWTH SCAN 2026-12-16
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-16
---


# GitHub 增长扫描报告（2026-12-16）


> **生成时间**：2026-12-16 01:34 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 247 |
| 有效候选（去噪后）| 247 |

| 命中增长阈值 | 12 |
| 本次自动订阅 | **12** |

| 现有订阅总数 | 155 → 167 |

| 基线快照仓库数 | 308 → 313 |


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

| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | **435.5** | 12,195 | 28天 | Python | 爆发 435.5/天 · 🤖 Agent 435.5/天 | The bitter lesson, applied to agent harnesses: preset workflows help weaker models but hol |

| [openbot-hub/openbot](https://github.com/openbot-hub/openbot) | **138.0** | 17,115 | 124天 | TypeScript | 🤖 Agent 138.0/天 | OpenBot — Run a team of AI agents on your computer. Bring Codex, Claude Code, Gemini and G |



### 📊 Data Agent（4）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [agentscope-ai/QwenPaw-Data](https://github.com/agentscope-ai/QwenPaw-Data) | **22.0** | 245 | 155天 | Python | 📊 Data Agent 22.0/天 | Agentic enterprise data analytics: semantic grounding (DataBridge), reusable methods (Skil |

| [jackson-cmd/zeus-options-terminal](https://github.com/jackson-cmd/zeus-options-terminal) | **20.4** | 674 | 33天 | Python | 📊 Data Agent 20.4/天 | Self-hosted, all-in-one options trading terminal: live positions & Greeks, P/L and risk, e |

| [ray-r-ren/agent-apprenticeship](https://github.com/ray-r-ren/agent-apprenticeship) | **8.7** | 1,565 | 179天 | Python | 📊 Data Agent 8.7/天 | The living ecosystem where AI agents complete tasks through workflow loops, improve throug |

| [kukemc/bili-cli](https://github.com/kukemc/bili-cli) | **8.0** | 446 | 56天 | Python | 📊 Data Agent 8.0/天 | 为 AI Agent 设计的哔哩哔哩命令行工具：扫码登录、看视频、评论、私信、发动态、投稿，全部 JSON 输出 |



### 🧑‍💼 Personal Agent（5）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [BotHarness/DeepSeekBot](https://github.com/BotHarness/DeepSeekBot) | **12.5** | 1,112 | 89天 | TypeScript | 🧑‍💼 Personal Agent 12.5/天 | Open-source GrokBot alternative built on DeepSeek Harness. Build your personal bot team: m |

| [composio-community/open-dot](https://github.com/composio-community/open-dot) | **9.7** | 745 | 77天 | TypeScript | 🧑‍💼 Personal Agent 9.7/天 | Open-source personal AI agents that work on their own, on their own computers. Mac app, Op |

| [nikships/muse-cli](https://github.com/nikships/muse-cli) | **9.0** | 224 | 93天 | Python | 🧑‍💼 Personal Agent 9.0/天 | CLI for your personal muse.ai AI agent: chat, side chats, feed, goals, ideas, and sessions |

| [cesaroeduardo/clara-finance](https://github.com/cesaroeduardo/clara-finance) | **8.7** | 295 | 34天 | TypeScript | 🧑‍💼 Personal Agent 8.7/天 | Personal finance project with an agent like grandma. |

| [pinganbbOvO/ai-companion-kit](https://github.com/pinganbbOvO/ai-companion-kit) | **8.5** | 580 | 68天 | JavaScript | 🧑‍💼 Personal Agent 8.5/天 | 给你的 AI 一副身体，和一点人味 —— 会记事、会看场合的 QQ 陪聊 + 能控制安卓手机的 MCP |



### 📚 学习手册 / Handbook（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [flowith-ai/awesome-gpt-6.3-astra](https://github.com/flowith-ai/awesome-gpt-6.3-astra) | **118.3** | 355 | 3天 | JavaScript | 📚 学习手册 / Handbook 118.3/天 | 2,908 things people made with GPT-6.3 Astra on X, with covers, MP4s and how they were made |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 2326.6 | — | 2326.6 | 2101.9 | 27,919 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1149.2 | — | 1149.2 | 729.0 | 213,752 | agent | ✅ |

| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | 618.0 | 618.0 | 84.3 | 369.5 | 12,647 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 591.5 | — | 591.5 | 401.6 | 49,097 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 567.4 | — | 567.4 | 38.1 | 25,532 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 488.4 | — | 488.4 | 360.5 | 87,918 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 464.0 | — | 464.0 | 76.1 | 31,554 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 455.0 | — | 455.0 | 236.3 | 19,109 | agent | ✅ |

| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 435.5 | — | 435.5 | n/a | 12,195 | agent | — |

| [51bodila/awesome-chatgpt-trading](https://github.com/51bodila/awesome-chatgpt-trading) | 369.3 | — | 369.3 | 71.1 | 1,108 | handbook | ✅ |

| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | 357.5 | — | 103.3 | 357.5 | 6,301 | agent | ✅ |

| [nexu-io/opengame](https://github.com/nexu-io/opengame) | 348.8 | — | 348.8 | 77.1 | 6,976 | agent | ✅ |

| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 317.9 | — | 317.9 | 66.1 | 7,629 | agent | ✅ |

| [arjun988/blender-skills](https://github.com/arjun988/blender-skills) | 306.4 | — | 49.4 | 306.4 | 8,046 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 306.1 | — | 306.1 | 120.2 | 18,058 | agent/handbook | ✅ |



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
