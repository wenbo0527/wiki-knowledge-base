---
title: GITHUB GROWTH SCAN 2026-11-25
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-11-25
---


# GitHub 增长扫描报告（2026-11-25）


> **生成时间**：2026-11-25 01:34 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 236 |
| 有效候选（去噪后）| 234 |

| 命中增长阈值 | 3 |
| 本次自动订阅 | **3** |

| 现有订阅总数 | 155 → 158 |

| 基线快照仓库数 | 256 → 257 |


## 二、各分类阈值

| 分类 | 最低 ⭐/天 | 最低总 stars | 单次上限 |
|:---|---:|---:|---:|

| 🤖 Agent | 25.0 | 500 | 8 |

| 📊 Data Agent | 8.0 | 200 | 8 |

| 🧑‍💼 Personal Agent | 8.0 | 200 | 8 |

| 📚 学习手册 / Handbook | 12.0 | 300 | 8 |

| 🔥 通用爆发线 | 300.0 | — | — |


## 三、本次命中（自动订阅）


### 📊 Data Agent（3）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [dream-num/dsh-univer-office](https://github.com/dream-num/dsh-univer-office) | **8.0** | 757 | 101天 | TypeScript | 📊 Data Agent 8.0/天 | Give DeepSeek Harness a real office environment.  Univer Office Plugin brings spreadsheets |

| [cporter202/stock-market-signal-automation](https://github.com/cporter202/stock-market-signal-automation) | **8.0** | 385 | 164天 | — | 📊 Data Agent 8.0/天 | Build your own data-driven market edge with swing-trade signal webhooks, dashboards, alert |

| [lucky-Luor/bilibili-douyin-notes](https://github.com/lucky-Luor/bilibili-douyin-notes) | **8.0** | 207 | 54天 | Python | 📊 Data Agent 8.0/天 | 把 B站 / 抖音 / YouTube / 小红书视频一键整理成 Markdown 课堂笔记的 AI Agent Skill：字幕抓取 + 本地语音识别 + 笔记模板，免登录、不调 |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1199.7 | — | 1199.7 | 550.0 | 197,943 | agent | ✅ |

| [xerj-org/xerj](https://github.com/xerj-org/xerj) | 1112.0 | — | 145.1 | 1112.0 | 21,323 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 1019.2 | — | 1019.2 | 113.0 | 24,460 | agent | ✅ |

| [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) | 916.0 | — | 32.9 | 916.0 | 5,631 | agent/data_agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 660.9 | — | 660.9 | 557.0 | 40,977 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 617.4 | — | 617.4 | 146.0 | 29,017 | agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 550.7 | — | 550.7 | 354.0 | 11,564 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 489.6 | — | 489.6 | 399.0 | 77,843 | agent | ✅ |

| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 440.0 | — | 128.9 | 440.0 | 10,567 | agent | ✅ |

| [ScrapeCreators/social-media-research-skills](https://github.com/ScrapeCreators/social-media-research-skills) | 421.0 | — | 45.9 | 421.0 | 7,807 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 411.0 | — | 311.6 | 411.0 | 11,840 | agent/handbook | ✅ |

| [kaomei/stickman-video-director](https://github.com/kaomei/stickman-video-director) | 387.0 | — | 70.9 | 387.0 | 8,011 | agent | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 363.6 | — | 363.6 | 6.0 | 24,723 | agent | ✅ |

| [agentverse-os/AgentVerse-OS](https://github.com/agentverse-os/AgentVerse-OS) | 342.0 | — | 14.4 | 342.0 | 1,038 | personal_agent | ✅ |

| [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) | 332.0 | — | 123.4 | 332.0 | 8,882 | agent | ✅ |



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
