---
title: GITHUB GROWTH SCAN 2026-12-03
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-12-03
---


# GitHub 增长扫描报告（2026-12-03）


> **生成时间**：2026-12-03 11:25 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 241 |
| 有效候选（去噪后）| 241 |

| 命中增长阈值 | 12 |
| 本次自动订阅 | **12** |

| 现有订阅总数 | 155 → 167 |

| 基线快照仓库数 | 263 → 273 |


## 二、各分类阈值

| 分类 | 最低 ⭐/天 | 最低总 stars | 单次上限 |
|:---|---:|---:|---:|

| 🤖 Agent | 25.0 | 500 | 8 |

| 📊 Data Agent | 8.0 | 200 | 8 |

| 🧑‍💼 Personal Agent | 8.0 | 200 | 8 |

| 📚 学习手册 / Handbook | 12.0 | 300 | 8 |

| 🔥 通用爆发线 | 300.0 | — | — |


## 三、本次命中（自动订阅）


### 🤖 Agent（4）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [wrong-nebula/forma](https://github.com/wrong-nebula/forma) | **1239.0** | 1,239 | 1天 | Rust | 爆发 1239.0/天 · 🤖 Agent 1239.0/天 | A 1.2 MB pure-Rust rewrite of headless Blender built for AI agents — 3D B-rep modeling eng |

| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | **506.8** | 5,575 | 11天 | Rust | 爆发 506.8/天 · 🤖 Agent 506.8/天 | Don't rewrite it in Rust. Rewrite the 5% that's slow: profile your app, port the hot funct |

| [scenario-labs/blender-plugin](https://github.com/scenario-labs/blender-plugin) | **106.1** | 1,656 | 94天 | Python | 🤖 Agent 106.1/天 | Scenario for Blender: AI images, video, 3D and PBR materials in the viewport, plus a local |

| [erkamyaman/safe-anything](https://github.com/erkamyaman/safe-anything) | **97.7** | 977 | 10天 | Rust | 🤖 Agent 97.7/天 | Find the holes before someone else does. A security reviewer for your code and your AI age |



### 📊 Data Agent（2）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [brainintelli/BioSignal-Guided-LLM-Reinforcement-Learning](https://github.com/brainintelli/BioSignal-Guided-LLM-Reinforcement-Learning) | **53.0** | 477 | 9天 | Python | 📊 Data Agent 53.0/天 · 📚 学习手册 / Handbook 53.0/天 | Biosignal-guided reinforcement learning for LLM agents: offline organoid neural recordings |

| [zzhahn/a_stock_level2_data](https://github.com/zzhahn/a_stock_level2_data) | **8.9** | 425 | 65天 | — | 📊 Data Agent 8.9/天 | A股level2行情数据接口 level2行情 level2数据 level2接口 level2实时行情 L2实时行情 level2实时 L2实时 实时level2 实时L2 实时 |



### 🧑‍💼 Personal Agent（5）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [Roberts-wei-60/continue-dev-pro-2026](https://github.com/Roberts-wei-60/continue-dev-pro-2026) | **81.8** | 327 | 4天 | Rust | 🧑‍💼 Personal Agent 81.8/天 | Continue Dev Pro 2026 for Windows 10/11. Autocompletes code and answers questions about yo |

| [infinitary-labs/infinitary-apps](https://github.com/infinitary-labs/infinitary-apps) | **48.4** | 629 | 13天 | TypeScript | 🧑‍💼 Personal Agent 48.4/天 | Your own AI studio with a crew of AI agents. Open-source desktop app with an iPhone and iP |

| [TobyWang1996/animon](https://github.com/TobyWang1996/animon) | **14.0** | 205 | 18天 | Python | 🧑‍💼 Personal Agent 14.0/天 | A character-based AI companion prototype with local memory and optional voice interaction. |

| [earayu/Mingle](https://github.com/earayu/Mingle) | **10.2** | 215 | 21天 | TypeScript | 🧑‍💼 Personal Agent 10.2/天 | Bring your agent companion into the chat apps you already use. Runs on your machine, no se |

| [wanshuiyin/SuperARIS](https://github.com/wanshuiyin/SuperARIS) | **9.0** | 215 | 24天 | Python | 🧑‍💼 Personal Agent 9.0/天 | SuperARIS — Your personal research agent with ARIS (Auto Research In Sleep), powered by a  |



### 📚 学习手册 / Handbook（2）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [brainintelli/BioSignal-Guided-LLM-Reinforcement-Learning](https://github.com/brainintelli/BioSignal-Guided-LLM-Reinforcement-Learning) | **53.0** | 477 | 9天 | Python | 📊 Data Agent 53.0/天 · 📚 学习手册 / Handbook 53.0/天 | Biosignal-guided reinforcement learning for LLM agents: offline organoid neural recordings |

| [itsdecodingai/building-a-coding-agent-from-scratch-course](https://github.com/itsdecodingai/building-a-coding-agent-from-scratch-course) | **12.8** | 1,328 | 166天 | Python | 📚 学习手册 / Handbook 12.8/天 | Learn harness engineering by building Claude Code from scratch. Free, open-source course:  |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [wrong-nebula/forma](https://github.com/wrong-nebula/forma) | 1239.0 | — | 1239.0 | n/a | 1,239 | agent | — |

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1170.9 | — | 1170.9 | 708.7 | 203,733 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 782.6 | — | 782.6 | 57.5 | 25,042 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 642.5 | — | 642.5 | 464.5 | 44,977 | agent | ✅ |

| [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) | 554.4 | — | 59.5 | 554.4 | 10,643 | agent/data_agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 549.6 | — | 549.6 | 136.2 | 30,229 | agent | ✅ |

| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 506.8 | — | 506.8 | n/a | 5,575 | agent | — |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 495.2 | — | 495.2 | 431.6 | 14,362 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 489.3 | — | 489.3 | 471.0 | 81,710 | agent | ✅ |

| [nightly-labs/openbot](https://github.com/nightly-labs/openbot) | 388.9 | — | 123.2 | 388.9 | 13,793 | agent | ✅ |

| [n8n-io/nod](https://github.com/n8n-io/nod) | 382.6 | — | 92.7 | 382.6 | 6,301 | personal_agent | ✅ |

| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 357.7 | — | 152.8 | 357.7 | 13,749 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 336.6 | — | 313.7 | 336.6 | 14,746 | agent/handbook | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 322.5 | — | 322.5 | 11.3 | 24,836 | agent | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 307.6 | — | 307.6 | 237.2 | 24,607 | agent | ✅ |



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
