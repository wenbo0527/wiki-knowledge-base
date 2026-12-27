---
title: GITHUB GROWTH SCAN 2026-12-28
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-28
---


# GitHub 增长扫描报告（2026-12-28）


> **生成时间**：2026-12-28 01:34 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 259 |
| 有效候选（去噪后）| 259 |

| 命中增长阈值 | 20 |
| 本次自动订阅 | **17** |

| 现有订阅总数 | 155 → 172 |

| 基线快照仓库数 | 344 → 348 |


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

| [superdesk-one/superdesk](https://github.com/superdesk-one/superdesk) | **252.1** | 1,765 | 7天 | — | 🤖 Agent 252.1/天 | AI analytic desk + Hybrid terminal for tokenized stocks, RWA, IPOs and crypto. MCP server  |



### 📊 Data Agent（6）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [DeshmukhDong7/splunk-universal-forwarder](https://github.com/DeshmukhDong7/splunk-universal-forwarder) | **44.4** | 622 | 14天 | Rust | 📊 Data Agent 44.4/天 | Splunk Universal Forwarder is a lightweight agent that collects log and event data from Wi |

| [Billyhub86/datadog-agent](https://github.com/Billyhub86/datadog-agent) | **44.2** | 619 | 14天 | Rust | 📊 Data Agent 44.2/天 | Datadog Agent is monitoring software that collects metrics, logs, and traces from your hos |

| [chaw1/datakeel](https://github.com/chaw1/datakeel) | **11.7** | 758 | 65天 | Python | 📊 Data Agent 11.7/天 | Local-first workbench for auditable AI datasets, traceable business metrics, and human-app |

| [AmphionTeam/AmphionLive](https://github.com/AmphionTeam/AmphionLive) | **11.7** | 526 | 45天 | Python | 📊 Data Agent 11.7/天 | AmphionLive: An open-source full-duplex voice interaction agent. Open models, data, and ha |

| [franzenzenhofer/big-arrow-on-the-screen](https://github.com/franzenzenhofer/big-arrow-on-the-screen) | **11.2** | 899 | 80天 | Swift | 📊 Data Agent 11.2/天 | Let your AI agents paint big arrows, boxes and text on your Mac screen. One CLI, click-thr |

| [ray-r-ren/agent-apprenticeship](https://github.com/ray-r-ren/agent-apprenticeship) | **8.2** | 1,566 | 191天 | Python | 📊 Data Agent 8.2/天 | The living ecosystem where AI agents complete tasks through workflow loops, improve throug |



### 🧑‍💼 Personal Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [agentverse-os/AgentVerse-OS](https://github.com/agentverse-os/AgentVerse-OS) | **13.5** | 1,413 | 105天 | Rust | 🧑‍💼 Personal Agent 13.5/天 | Personal cloud OS for a developer and their AI agents on a single server. One-command inst |

| [hardenrun/aif](https://github.com/hardenrun/aif) | **13.3** | 1,966 | 148天 | — | 🧑‍💼 Personal Agent 13.3/天 | On device Firewall for Coding and Personal Agents |

| [raullenchai/esp32-thinks](https://github.com/raullenchai/esp32-thinks) | **12.0** | 274 | 75天 | Shell | 🧑‍💼 Personal Agent 12.0/天 | A multi-model Muse: personal AI voice assistant on ESP32 - wake word or knob, any OpenAI-c |

| [BotHarness/DeepSeekBot](https://github.com/BotHarness/DeepSeekBot) | **11.3** | 1,138 | 101天 | TypeScript | 🧑‍💼 Personal Agent 11.3/天 | Open-source GrokBot alternative built on DeepSeek Harness. Build your personal bot team: m |

| [chenkezhen480/dsh-world](https://github.com/chenkezhen480/dsh-world) | **10.9** | 700 | 64天 | TypeScript | 🧑‍💼 Personal Agent 10.9/天 | 给TA一个完整的世界（基于液态神经网络的自演化情绪，自唤醒的主动世界线，记忆架构，配套的压缩策略，人设卡，多对外渠道，多世界实例运转等多项能力）将你的dsh改造为面向个人陪伴场景下 |

| [Chisiki1/muse-agent-operations-kit](https://github.com/Chisiki1/muse-agent-operations-kit) | **10.7** | 494 | 46天 | Python | 🧑‍💼 Personal Agent 10.7/天 | An adoption kit for operating a personal AI agent (Muse) over time: a self-improvement loo |

| [wudilyy999/owndesk](https://github.com/wudilyy999/owndesk) | **10.3** | 598 | 58天 | TypeScript | 🧑‍💼 Personal Agent 10.3/天 | Self-hosted personal computer agent with a live desktop, human handoff and reusable manual |

| [TobyWang1996/animon](https://github.com/TobyWang1996/animon) | **9.5** | 410 | 43天 | Python | 🧑‍💼 Personal Agent 9.5/天 | A character-based AI companion prototype with local memory and optional voice interaction. |



### 📚 学习手册 / Handbook（2）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [scottstts/Threejs-Awesome-Graphics-Agent-Skills](https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills) | **38.0** | 1,210 | 190天 | JavaScript | 📚 学习手册 / Handbook 38.0/天 | A three.js agent skills for producing awesome graphics for scenes and games |

| [The-Web-Scraping-Insider/awesome-web-scraping-skills](https://github.com/The-Web-Scraping-Insider/awesome-web-scraping-skills) | **12.0** | 317 | 31天 | Python | 📚 学习手册 / Handbook 12.0/天 | A curated, auto-ranked list of Agent Skills that teach Claude Code, Cursor, Codex and othe |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 3767.7 | — | 3767.7 | 943.2 | 45,212 | agent | ✅ |

| [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go) | 1886.5 | — | 1294.3 | 1886.5 | 81,544 | agent | ✅ |

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 1674.4 | — | 1674.4 | 884.2 | 40,186 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1113.3 | — | 1113.3 | 441.1 | 220,442 | agent | ✅ |

| [Ebony-Vinyl/dsh-our-free-model](https://github.com/Ebony-Vinyl/dsh-our-free-model) | 1089.4 | — | 1089.4 | 280.1 | 102,404 | agent | ✅ |

| [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | 672.2 | — | 159.7 | 672.2 | 14,215 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 555.4 | — | 555.4 | 229.1 | 52,763 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 471.5 | — | 471.5 | 155.0 | 90,521 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 452.6 | — | 452.6 | 12.0 | 25,800 | agent | ✅ |

| [PycKamil/skyfall](https://github.com/PycKamil/skyfall) | 447.7 | — | 447.7 | 86.0 | 3,134 | data_agent | ✅ |

| [doorlessai/stickman-video-director](https://github.com/doorlessai/stickman-video-director) | 433.1 | — | 100.7 | 433.1 | 14,706 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 415.9 | — | 415.9 | 91.0 | 33,268 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 404.1 | — | 404.1 | 83.0 | 21,823 | agent | ✅ |

| [PopostAI/popost](https://github.com/PopostAI/popost) | 399.1 | — | 316.8 | 399.1 | 12,037 | agent | ✅ |

| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 371.6 | — | 371.6 | 77.0 | 14,863 | agent | ✅ |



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
