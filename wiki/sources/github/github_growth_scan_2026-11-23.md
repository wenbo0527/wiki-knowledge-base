---
title: GITHUB GROWTH SCAN 2026-11-23
author: 尼克·弗瑞 🕵️

product_domain: PD-SOURCE
doc_type: 其他
tags: [github, growth, scan, agent]

date: 2026-11-23
---


# GitHub 增长扫描报告（2026-11-23）


> **生成时间**：2026-11-23 01:33 CST

> **维护者**：尼克·弗瑞 🕵️

> **脚本**：`scripts/github_growth_scanner.py`（cron 每周日 22:00）

> **检测方式**：轨道A 出生速度（stars÷存活天数）+ 轨道B 快照差分（两次运行间的 stars 增量÷间隔天数）

> **注意**：GitHub `stargazers` 时间戳端点在本环境全仓库 404，无法取精确 stars/day，故用双轨近似

---


## 一、概览

| 指标 | 值 |
|:---|---:|

| 检索命中（去重）| 235 |
| 有效候选（去噪后）| 233 |

| 命中增长阈值 | 10 |
| 本次自动订阅 | **9** |

| 现有订阅总数 | 142 → 151 |

| 基线快照仓库数 | 249 → 251 |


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

| [vstorm-co/agenticos](https://github.com/vstorm-co/agenticos) | **96.0** | 716 | 114天 | Python | 🤖 Agent 96.0/天 | Open-source, self-hosted AI agent platform for your company's AI teammates. Build, run and |

| [anomalyco/browse](https://github.com/anomalyco/browse) | **37.9** | 985 | 26天 | TypeScript | 🤖 Agent 37.9/天 | Let your AI agents use your real browser: an MCP server and a Chromium extension |

| [AminBlg/SimpleEnglish](https://github.com/AminBlg/SimpleEnglish) | **37.4** | 4,643 | 124天 | Python | 🤖 Agent 37.4/天 | Agent skill: make LLMs write docs in ASD-STE100 Simplified Technical |

| [alexgaoth/awesome-reverse-engineered](https://github.com/alexgaoth/awesome-reverse-engineered) | **36.2** | 1,520 | 42天 | Python | 🤖 Agent 36.2/天 · 📚 学习手册 / Handbook 36.2/天 | Don't reverse engineer it twice. 17,000+ open-source tools built by reverse engineering cl |

| [Waishnav/devspace](https://github.com/Waishnav/devspace) | **34.4** | 5,535 | 161天 | TypeScript | 🤖 Agent 34.4/天 | Minimal Coding Agent Harness on MCP for ChatGPT, Claude, Hermes, Grok Bot, OpenClaw |

| [hanzohanzhe/Grandet](https://github.com/hanzohanzhe/Grandet) | **30.5** | 1,465 | 48天 | JavaScript | 🤖 Agent 30.5/天 | Find the cheapest API for any model and connect it from your AI agent: Grandet Skill and a |

| [BuilderIO/skills](https://github.com/BuilderIO/skills) | **28.4** | 4,681 | 165天 | JavaScript | 🤖 Agent 28.4/天 | Skills for agents |

| [hujjun/mcd-saver-strategist](https://github.com/hujjun/mcd-saver-strategist) | **25.4** | 1,116 | 44天 | Python | 🤖 Agent 25.4/天 | 麦当劳省钱点餐助手（麦门精算师）｜麦当劳优惠券组合优化 Skill：拉取麦当劳菜单与全部可用优惠券，算出最省的点餐组合，巨无霸套餐 ¥47 → ¥21.9（省 53%）。McDon |



### 🧑‍💼 Personal Agent（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [christinesoft17/claude-desktop-app-win](https://github.com/christinesoft17/claude-desktop-app-win) | **316.0** | 316 | 1天 | — | 爆发 316.0/天 · 🧑‍💼 Personal Agent 316.0/天 | Anthropic Claude Desktop App - AI assistant application for conversational interaction, do |



### 📚 学习手册 / Handbook（1）


| 仓库 | ⭐/天 | 总⭐ | 存活 | 语言 | 命中原因 | 简介 |
|:---|---:|---:|---:|:---|:---|:---|

| [alexgaoth/awesome-reverse-engineered](https://github.com/alexgaoth/awesome-reverse-engineered) | **36.2** | 1,520 | 42天 | Python | 🤖 Agent 36.2/天 · 📚 学习手册 / Handbook 36.2/天 | Don't reverse engineer it twice. 17,000+ open-source tools built by reverse engineering cl |



## 四、增速 TOP 15（观察榜，未必已订阅）


| 仓库 | ⭐/天 | 出生速度 | 差分速度 | 总⭐ | 分类 | 已订阅 |
|:---|---:|---:|---:|---:|:---|:---:|

| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 1207.2 | — | 1207.2 | 591.1 | 196,767 | agent | ✅ |

| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 1100.9 | — | 1100.9 | 72.0 | 24,219 | agent | ✅ |

| [yetone/magpie](https://github.com/yetone/magpie) | 666.6 | — | 666.6 | 245.0 | 39,995 | agent | ✅ |

| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 637.6 | — | 637.6 | 169.0 | 28,690 | agent | ✅ |

| [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) | 593.1 | — | 22.6 | 593.1 | 3,816 | data_agent | ✅ |

| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 559.9 | — | 559.9 | 113.0 | 10,638 | agent | ✅ |

| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 490.3 | — | 490.3 | 406.0 | 76,983 | agent | ✅ |

| [simplexai-labs/linger](https://github.com/simplexai-labs/linger) | 478.0 | — | 313.2 | 478.0 | 3,758 | personal_agent | ✅ |

| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 425.0 | — | 120.0 | 425.0 | 9,599 | agent | ✅ |

| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | 390.0 | — | 68.1 | 390.0 | 10,289 | agent/handbook | ✅ |

| [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 374.4 | — | 374.4 | 8.0 | 24,708 | agent | ✅ |

| [christinesoft17/claude-desktop-app-win](https://github.com/christinesoft17/claude-desktop-app-win) | 316.0 | — | 316.0 | n/a | 316 | personal_agent | — |

| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 315.5 | — | 315.5 | 213.0 | 22,082 | agent | ✅ |

| [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 308.3 | — | 308.3 | 214.0 | 11,099 | agent/handbook | ✅ |

| [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) | 305.0 | — | 117.1 | 305.0 | 8,195 | agent | ✅ |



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
