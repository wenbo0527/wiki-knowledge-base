---
title: GITHUB GROWTH SCAN 2026-12-25
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-25
---


# GitHub 增长扫描报告（2026-12-25）


> **生成时间**：2026-12-25 01:35 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 256 |
| 有效候选（去噪后）| 256 |

| 命中增长阈值 | 23 |
| 本次自动订阅 | **19** |

| 现有订阅总数 | 155 → 174 |

| 基线快照仓库数 | 328 → 338 |


## 二、各分类阈值

| 分类 | 最低 ⭐/天 | 最低总 stars | 单次上限 |
|:---|---:|---:|---:|

| 🤖 Agent | 25.0 | 500 | 8 |

| 📊 Data Agent | 8.0 | 200 | 8 |

| 🧑‍💼 Personal Agent | 8.0 | 200 | 8 |

| 📚 学习手册 / Handbook | 12.0 | 300 | 8 |

| 🔥 通用爆发线 | 300.0 | — | — |


## 三、本次命中（自动订阅）


### 🤖 Agent（3）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go) | **1251.0** | 75,060 | 60天 | Dart | 爆发 1251.0/天 · 🤖 Agent 1251.0/天 | dsh-go — DeepSeek Harness Claude Code Codex Antigravity等Agent装进口袋：手机本机运行，也能遥控你的电脑。 |

| [HyunSeob/droidpod](https://github.com/HyunSeob/droidpod) | **67.6** | 946 | 14天 | Java | 🤖 Agent 67.6/天 | Give your AI agent a real phone. Turn a spare Android into a remote MCP server — one APK,  |

| [hridaya423/kelvin](https://github.com/hridaya423/kelvin) | **52.8** | 1,055 | 20天 | Rust | 🤖 Agent 52.8/天 | PCB design, reimagined. A free, open-source PCB design tool in Rust that opens and saves K |



### 📊 Data Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [PycKamil/skyfall](https://github.com/PycKamil/skyfall) | **634.0** | 2,536 | 4天 | Swift | 爆发 634.0/天 · 📊 Data Agent 634.0/天 | A local-first macOS computer-use agent powered by Gemma and Apple Core AI. It understands  |

| [openJiuwen-ai/iCode](https://github.com/openJiuwen-ai/iCode) | **33.0** | 626 | 87天 | Python | 📊 Data Agent 33.0/天 | A lightweight, extensible, fully offline development platform and agent/workflow toolkit f |

| [ant-intl/BizAgentBench](https://github.com/ant-intl/BizAgentBench) | **20.7** | 444 | 71天 | Python | 📊 Data Agent 20.7/天 | — |

| [duozokker/bridge-anything](https://github.com/duozokker/bridge-anything) | **15.7** | 518 | 33天 | — | 📊 Data Agent 15.7/天 | Your app needs data from software without an API. An agent skill that builds the bridge (R |

| [liujh0729-jpg/AI-enterprise-OEM](https://github.com/liujh0729-jpg/AI-enterprise-OEM) | **12.7** | 576 | 51天 | TypeScript | 📊 Data Agent 12.7/天 | 项目简介：AI企业服务，包括Agent、营销、内容创作、CRM、OA、BI、RPA、邮箱、OKR等，支持财税、供销网络、法律服务、智库、物流、灵活用工、跨境出海等。支持SNS商务人 |

| [AmphionTeam/AmphionLive](https://github.com/AmphionTeam/AmphionLive) | **11.9** | 501 | 42天 | Python | 📊 Data Agent 11.9/天 | AmphionLive: An open-source full-duplex voice interaction agent. Open models, data, and ha |

| [franzenzenhofer/big-arrow-on-the-screen](https://github.com/franzenzenhofer/big-arrow-on-the-screen) | **11.7** | 899 | 77天 | Swift | 📊 Data Agent 11.7/天 | Let your AI agents paint big arrows, boxes and text on your Mac screen. One CLI, click-thr |

| [bitcloud-ai/Bittune](https://github.com/bitcloud-ai/Bittune) | **8.7** | 699 | 139天 | TypeScript | 📊 Data Agent 8.7/天 | Local-first engineering agent that deploys, benchmarks and tunes vLLM/SGLang inference ser |



### 🧑‍💼 Personal Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [hardenrun/aif](https://github.com/hardenrun/aif) | **13.6** | 1,966 | 145天 | — | 🧑‍💼 Personal Agent 13.6/天 | On device Firewall for Coding and Personal Agents |

| [BotHarness/DeepSeekBot](https://github.com/BotHarness/DeepSeekBot) | **11.6** | 1,133 | 98天 | TypeScript | 🧑‍💼 Personal Agent 11.6/天 | Open-source GrokBot alternative built on DeepSeek Harness. Build your personal bot team: m |

| [chenkezhen480/dsh-world](https://github.com/chenkezhen480/dsh-world) | **11.3** | 688 | 61天 | TypeScript | 🧑‍💼 Personal Agent 11.3/天 | 给TA一个完整的世界（基于液态神经网络的自演化情绪，自唤醒的主动世界线，记忆架构，配套的压缩策略，人设卡，多对外渠道，多世界实例运转等多项能力）将你的dsh改造为面向个人陪伴场景下 |

| [Chisiki1/muse-agent-operations-kit](https://github.com/Chisiki1/muse-agent-operations-kit) | **11.1** | 477 | 43天 | Python | 🧑‍💼 Personal Agent 11.1/天 | An adoption kit for operating a personal AI agent (Muse) over time: a self-improvement loo |

| [wudilyy999/owndesk](https://github.com/wudilyy999/owndesk) | **10.7** | 589 | 55天 | TypeScript | 🧑‍💼 Personal Agent 10.7/天 | Self-hosted personal computer agent with a live desktop, human handoff and reusable manual |

| [TobyWang1996/animon](https://github.com/TobyWang1996/animon) | **9.6** | 385 | 40天 | Python | 🧑‍💼 Personal Agent 9.6/天 | A character-based AI companion prototype with local memory and optional voice interaction. |

| [qybaihe/botark](https://github.com/qybaihe/botark) | **9.0** | 434 | 51天 | TypeScript | 🧑‍💼 Personal Agent 9.0/天 | All your personal AI agents (Grok Bot, ChatGPT Dot, Meta Muse, Hark & Hermes) in one nativ |

| [GHSaiMo/antigravity-mobile](https://github.com/GHSaiMo/antigravity-mobile) | **9.0** | 310 | 106天 | Go | 🧑‍💼 Personal Agent 9.0/天 | Multigravity — Open-source (MIT) native iOS & Android mobile companion for Google Antigrav |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 4724.2 | — | 4724.2 | 1469.2 | 42,518 | agent | ✅ |

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 1781.9 | — | 1781.9 | 788.4 | 37,420 | agent | ✅ |

| [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | 1264.1 | — | 141.9 | 1264.1 | 12,200 | agent | ✅ |

| [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go) | 1251.0 | — | 1251.0 | n/a | 75,060 | agent | — |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1124.2 | — | 1124.2 | 515.1 | 219,215 | agent | ✅ |

| [Ebony-Vinyl/dsh-our-free-model](https://github.com/Ebony-Vinyl/dsh-our-free-model) | 1115.9 | — | 1115.9 | 330.4 | 101,546 | agent | ✅ |

| [PopostAI/popost](https://github.com/PopostAI/popost) | 833.8 | — | 299.0 | 833.8 | 10,466 | agent | ✅ |

| [PycKamil/skyfall](https://github.com/PycKamil/skyfall) | 634.0 | — | 634.0 | n/a | 2,536 | data_agent | — |

| [yetone/magpie](https://github.com/yetone/magpie) | 564.5 | — | 564.5 | 305.0 | 51,935 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 476.7 | — | 476.7 | 30.0 | 25,740 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 476.4 | — | 476.4 | 220.7 | 90,032 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 428.5 | — | 428.5 | 244.4 | 32,994 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 423.2 | — | 423.2 | 169.4 | 21,584 | agent | ✅ |

| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 392.2 | — | 392.2 | 165.4 | 14,513 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 280.9 | — | 280.9 | 121.0 | 19,102 | agent/handbook | ✅ |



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
