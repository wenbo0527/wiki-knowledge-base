---
title: GITHUB GROWTH SCAN 2026-12-30
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-30
---


# GitHub 增长扫描报告（2026-12-30）


> **生成时间**：2026-12-30 01:35 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 260 |
| 有效候选（去噪后）| 260 |

| 命中增长阈值 | 17 |
| 本次自动订阅 | **14** |

| 现有订阅总数 | 155 → 169 |

| 基线快照仓库数 | 349 → 351 |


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

| [DevnorsAI/devnors-data-mcp](https://github.com/DevnorsAI/devnors-data-mcp) | **14.0** | 1,024 | 158天 | Python | 📊 Data Agent 14.0/天 | MCP Server：让 AI Agent 用一个 API Key 调用中国数据——裁判文书检索、法律法规、企业工商信息查询与企业风险、海关编码（HS编码）、论文与专利检索、招投标 |



### 📊 Data Agent（6）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [DevnorsAI/devnors-data-mcp](https://github.com/DevnorsAI/devnors-data-mcp) | **14.0** | 1,024 | 158天 | Python | 📊 Data Agent 14.0/天 | MCP Server：让 AI Agent 用一个 API Key 调用中国数据——裁判文书检索、法律法规、企业工商信息查询与企业风险、海关编码（HS编码）、论文与专利检索、招投标 |

| [AmphionTeam/AmphionLive](https://github.com/AmphionTeam/AmphionLive) | **14.0** | 553 | 47天 | Python | 📊 Data Agent 14.0/天 | AmphionLive: An open-source full-duplex voice interaction agent. Open models, data, and ha |

| [liujh0729-jpg/AI-enterprise-OEM](https://github.com/liujh0729-jpg/AI-enterprise-OEM) | **12.1** | 677 | 56天 | TypeScript | 📊 Data Agent 12.1/天 | 项目简介：AI企业服务，包括Agent、营销、内容创作、CRM、OA、BI、RPA、邮箱、OKR等，支持财税、供销网络、法律服务、智库、物流、灵活用工、跨境出海等。支持SNS商务人 |

| [chaw1/datakeel](https://github.com/chaw1/datakeel) | **11.3** | 759 | 67天 | Python | 📊 Data Agent 11.3/天 | Local-first workbench for auditable AI datasets, traceable business metrics, and human-app |

| [franzenzenhofer/big-arrow-on-the-screen](https://github.com/franzenzenhofer/big-arrow-on-the-screen) | **11.0** | 903 | 82天 | Swift | 📊 Data Agent 11.0/天 | Let your AI agents paint big arrows, boxes and text on your Mac screen. One CLI, click-thr |

| [ray-r-ren/agent-apprenticeship](https://github.com/ray-r-ren/agent-apprenticeship) | **8.1** | 1,564 | 193天 | Python | 📊 Data Agent 8.1/天 | The living ecosystem where AI agents complete tasks through workflow loops, improve throug |



### 🧑‍💼 Personal Agent（8）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [agentverse-os/AgentVerse-OS](https://github.com/agentverse-os/AgentVerse-OS) | **13.2** | 1,415 | 107天 | Rust | 🧑‍💼 Personal Agent 13.2/天 | Personal cloud OS for a developer and their AI agents on a single server. One-command inst |

| [hardenrun/aif](https://github.com/hardenrun/aif) | **13.1** | 1,966 | 150天 | — | 🧑‍💼 Personal Agent 13.1/天 | On device Firewall for Coding and Personal Agents |

| [TobyWang1996/animon](https://github.com/TobyWang1996/animon) | **13.0** | 432 | 45天 | Python | 🧑‍💼 Personal Agent 13.0/天 | A character-based AI companion prototype with local memory and optional voice interaction. |

| [BotHarness/DeepSeekBot](https://github.com/BotHarness/DeepSeekBot) | **11.1** | 1,147 | 103天 | TypeScript | 🧑‍💼 Personal Agent 11.1/天 | Open-source GrokBot alternative built on DeepSeek Harness. Build your personal bot team: m |

| [earayu/Mingle](https://github.com/earayu/Mingle) | **11.0** | 252 | 48天 | TypeScript | 🧑‍💼 Personal Agent 11.0/天 | Bring your agent companion into the chat apps you already use. Runs on your machine, no se |

| [chenkezhen480/dsh-world](https://github.com/chenkezhen480/dsh-world) | **10.7** | 709 | 66天 | TypeScript | 🧑‍💼 Personal Agent 10.7/天 | 给TA一个完整的世界（基于液态神经网络的自演化情绪，自唤醒的主动世界线，记忆架构，多对外渠道，多世界实例运转等多项能力）将你的dsh改造为面向个人陪伴场景下的Personal Ag |

| [Chisiki1/muse-agent-operations-kit](https://github.com/Chisiki1/muse-agent-operations-kit) | **10.4** | 501 | 48天 | Python | 🧑‍💼 Personal Agent 10.4/天 | An adoption kit for operating a personal AI agent (Muse) over time: a self-improvement loo |

| [wudilyy999/owndesk](https://github.com/wudilyy999/owndesk) | **10.0** | 599 | 60天 | TypeScript | 🧑‍💼 Personal Agent 10.0/天 | Self-hosted personal computer agent with a live desktop, human handoff and reusable manual |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 3348.1 | — | 3348.1 | 764.5 | 46,874 | agent | ✅ |

| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 1606.4 | — | 1606.4 | 689.6 | 41,767 | agent | ✅ |

| [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go) | 1401.2 | — | 1301.2 | 1401.2 | 84,577 | agent | ✅ |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1108.6 | — | 1108.6 | 689.6 | 221,712 | agent | ✅ |

| [Ebony-Vinyl/dsh-our-free-model](https://github.com/Ebony-Vinyl/dsh-our-free-model) | 1072.6 | — | 1072.6 | 323.8 | 102,966 | agent | ✅ |

| [PopostAI/popost](https://github.com/PopostAI/popost) | 701.6 | — | 327.2 | 701.6 | 13,087 | agent | ✅ |

| [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | 601.6 | — | 172.2 | 601.6 | 15,669 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 549.8 | — | 549.8 | 262.8 | 53,333 | agent | ✅ |

| [openfilm/openfilm](https://github.com/openfilm/openfilm) | 541.7 | — | 140.3 | 541.7 | 12,064 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 469.4 | — | 469.4 | 276.8 | 91,054 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 438.5 | — | 438.5 | 28.0 | 25,870 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 408.0 | — | 408.0 | 99.9 | 33,453 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 396.3 | — | 396.3 | 138.9 | 22,193 | agent | ✅ |

| [PycKamil/skyfall](https://github.com/PycKamil/skyfall) | 367.7 | — | 367.7 | 71.0 | 3,309 | data_agent | ✅ |

| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 359.8 | — | 359.8 | 133.9 | 15,113 | agent | ✅ |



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
