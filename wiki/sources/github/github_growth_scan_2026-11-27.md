---
title: GITHUB GROWTH SCAN 2026-11-27
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-11-27
---


# GitHub 增长扫描报告（2026-11-27）


> **生成时间**：2026-11-27 01:33 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 241 |
| 有效候选（去噪后）| 240 |

| 命中增长阈值 | 5 |
| 本次自动订阅 | **5** |

| 现有订阅总数 | 155 → 160 |

| 基线快照仓库数 | 261 → 262 |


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

| [SonicloudTech/mouse-mcp](https://github.com/SonicloudTech/mouse-mcp) | **90.0** | 690 | 37天 | TypeScript | 🤖 Agent 90.0/天 | Hardware mouse MCP server for AI agents on Windows x64. USB HID control and voice dictatio |

| [makecindy/cindy](https://github.com/makecindy/cindy) | **84.9** | 10,693 | 126天 | TypeScript | 🤖 Agent 84.9/天 | Consider it done. The open-source AI agent that works out of the box · 想到，就能做到。开源、开箱即用的 AI |



### 📊 Data Agent（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [liujh0729-jpg/AI-enterprise-OEM](https://github.com/liujh0729-jpg/AI-enterprise-OEM) | **23.0** | 528 | 23天 | Dart | 📊 Data Agent 23.0/天 | 项目简介：AI企业服务，包括Agent、营销、内容创作、CRM、OA、BI、RPA、邮箱、OKR等，支持财税、供销网络、法律服务、智库、物流、灵活用工、跨境出海等。支持SNS商务人 |



### 🧑‍💼 Personal Agent（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [Elifrao01/you-com](https://github.com/Elifrao01/you-com) | **113.5** | 227 | 2天 | — | 🧑‍💼 Personal Agent 113.5/天 | You Com for Windows 10/11. Searches the web with an AI assistant that reads pages, summari |



### 📚 学习手册 / Handbook（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [Electricitysheep/dsh-handbook](https://github.com/Electricitysheep/dsh-handbook) | **29.0** | 1,029 | 105天 | HTML | 📚 学习手册 / Handbook 29.0/天 | DeepSeek Harness (dsh) 从 0 到 1 深度手册：安装/插件开发/性能调优/实测案例/同模型多 Agent 实测对比（中文 + 英文 PDF） |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1193.0 | — | 1193.0 | 645.0 | 199,230 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 948.5 | — | 948.5 | 91.0 | 24,661 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 655.7 | — | 655.7 | 537.0 | 41,967 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 598.9 | — | 598.9 | 169.0 | 29,348 | agent | ✅ |

| [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) | 551.0 | — | 39.9 | 551.0 | 6,895 | agent/data_agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 519.0 | — | 519.0 | 145.0 | 11,936 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 488.9 | — | 488.9 | 452.0 | 78,709 | agent | ✅ |

| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 427.0 | — | 136.1 | 427.0 | 11,429 | agent | ✅ |

| [nightly-labs/openbot](https://github.com/nightly-labs/openbot) | 404.0 | — | 106.2 | 404.0 | 11,148 | agent | ✅ |

| [n8n-io/nod](https://github.com/n8n-io/nod) | 399.0 | 144.0 | 62.5 | 399.0 | 3,873 | personal_agent | ✅ |

| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | 366.0 | — | 74.0 | 366.0 | 11,471 | agent/handbook | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 353.7 | — | 353.7 | 19.0 | 24,760 | agent | ✅ |

| [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) | 320.0 | — | 128.8 | 320.0 | 9,529 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 315.3 | — | 315.3 | 210.0 | 12,613 | agent/handbook | ✅ |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 313.2 | — | 313.2 | 215.0 | 23,176 | agent | ✅ |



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
