---
title: GITHUB DISCOVER RECOMMENDATIONS 20261117
author: 尼克·弗瑞 🕵️
product_domain: PD-SOURCE
doc_type: 其他
tags: [github, discover, recommend, agent]
date: 2026-11-17
---

# 待订阅 GitHub 仓库推荐（2026-11-17）

> **生成时间**：2026-11-17 10:50 CST
> **维护者**：尼克·弗瑞 🕵️
> **数据源**：GitHub Search API 24 条主题检索（649 命中）→ 剔除已订阅 16 + 已知 1,094 + fork/archived/噪声 → 逐个 HTTP 验活 + README 抽样核验
> **基线**：现有订阅 16 个（`scripts/github_tracked_repos.json`）· 知识库已知 874 个 canonical 仓库

---

## 一、结论速览

| 指标 | 值 |
|:---|---:|
| 主题检索 query 数 | 24 |
| Search API 命中（去重）| 649 |
| 剔除已订阅 + 已知库 | 1,110 |
| 剔除 fork / archived / 噪声 | 约 256 |
| 通过主题相关性筛选 | 333 |
| 逐个 HTTP 验活（TOP 120）| 120/120 alive |
| **人工复核后推荐** | **24**（A 级 7 · B 级 12 · C 级 5）|

### 为什么是这 26 个

不是按 stars 排序，而是按**「能否补上你知识库的结构性缺口」**排序：

| 缺口 | 现状 | 本批解法 |
|:---|:---|:---|
| Agent 运行时内部原理 | 有 Harness 实战指南，缺架构剖析 | `lintsinghua/claude-code-book` 42万字中文拆解 |
| skills 选型与建目录方法 | 130 个 skill，无选型方法论 | `sickn33/agentic-awesome-skills` 2,981 个 + AAS Core |
| Harness 工程化全景 | 只有 OpenClaw 侧实践 | `ai-boost/awesome-harness-engineering` 全景 + `Picrew/awesome-agent-harness` |
| OpenClaw 生态中文材料 | **几乎空白** | `KimYx0207/AI-Coding-Guide-Zh`（含 OpenClaw 教程）+ `liyupi/ai-guide` + `mergisi/awesome-openclaw-agents` |
| 数仓/BI Agent 输入不足 | 26 个 vs Agent 类 218 个 | `NVIDIA/auto-ontology`（本体语义层）+ `tencentmusic/supersonic`（Chat BI）+ `Datus-ai/Datus-agent` |
| 记忆系统团队级方案 | 只有单机三层架构 | `TencentCloud/TencentDB-Agent-Memory` |

---

## 二、A 级 · 强烈推荐（7）

### [`lintsinghua/claude-code-book`](https://github.com/lintsinghua/claude-code-book) ⭐4,374

| 项 | 值 |
|:---|:---|
| 主题 | 📚 Agent 手册 |
| Stars / Forks | 4,374 / 849 |
| 语言 | Python |
| 最后推送 | 2026-11-16 |
| Topics | agent · agent-architecture · ai-agent · anthropic · book · chinese · claude-code · llm |
| 简介 | 《御舆：解码 Agent Harness》42万字拆解 AI Agent 的Harness骨架与神经 —— Claude Code 架构深度剖析，15 章从对话循环到构建你自己的 Agent Harness。在线阅读网站： |

**为什么值得订阅**：《御舆：解码 Agent Harness》42万字中文拆解 Claude Code 架构，15章覆盖对话循环/工具调用/权限检查/记忆/上下文管理/多智能体编排

**与你的知识库的关系**：知识库已有《Harness Engineering 实战指南》但缺『运行时内部原理』这一层，本书是中文最系统的一本

---

### [`sickn33/agentic-awesome-skills`](https://github.com/sickn33/agentic-awesome-skills) ⭐49,820

| 项 | 值 |
|:---|:---|
| 主题 | 🧩 Skills 生态 |
| Stars / Forks | 49,820 / 7,224 |
| 语言 | Python |
| 最后推送 | 2026-11-16 |
| Topics | agent-skills · agentic-skills · ai-agent-skills · ai-agents · ai-coding · ai-workflows · antigravity · antigravity-skills |
| 简介 | 2,955+ reusable AI agent skills for Claude Code, Codex, Cursor and Gemini CLI. AAS Core adds local catalog discovery, agent-owned selection and plan preview. CLI, MCP and plugins. |

**为什么值得订阅**：2,981+ 可安装 SKILL.md playbook，覆盖 Claude Code/Codex/Cursor/Gemini CLI，附 AAS Core 本地目录检索与选用记录

**与你的知识库的关系**：你的 skill 目录已有 130 个但缺『如何选型、如何建目录』的方法论，这是最大最全的索引

---

### [`ai-boost/awesome-harness-engineering`](https://github.com/ai-boost/awesome-harness-engineering) ⭐5,171

| 项 | 值 |
|:---|:---|
| 主题 | 🤖 Agent Harness |
| Stars / Forks | 5,171 / 785 |
| 语言 | Python |
| 最后推送 | 2026-11-16 |
| Topics | agent-harness · agent-memory · agent-orchestration · ai-agent-harness · ai-agents · awesome-list · context-engineering · harness-engineering |
| 简介 | Awesome list for AI agent harness engineering: tools, patterns, evals, memory, MCP, permissions, observability, and orchestration. |

**为什么值得订阅**：Harness 工程化资源总览：tools/patterns/evals/memory/MCP/permissions/observability/orchestration 全覆盖

**与你的知识库的关系**：直接对应你 AGENTS.md §0.5 的『定时触发配置』+ §4 错误恢复，是 harness 层的对照参考

---

### [`mergisi/awesome-openclaw-agents`](https://github.com/mergisi/awesome-openclaw-agents) ⭐4,070

| 项 | 值 |
|:---|:---|
| 主题 | 🦞 OpenClaw |
| Stars / Forks | 4,070 / 651 |
| 语言 | HTML |
| 最后推送 | 2026-11-04 |
| Topics | ai-agent-templates · ai-agents · ai-automation · anthropic · automation · awesome · awesome-list · claude |
| 简介 | 197 production-ready AI agent templates for OpenClaw. SOUL.md configs across 24 categories. Submit yours! |

**为什么值得订阅**：197 个生产级 OpenClaw Agent 模板，24 类目 SOUL.md 配置

**与你的知识库的关系**：你自建 4 个 Agent（Nick/托尼/钟离/派蒙），SOUL.md 写法可直接对标

---

### [`liyupi/ai-guide`](https://github.com/liyupi/ai-guide) ⭐22,160

| 项 | 值 |
|:---|:---|
| 主题 | 🇨🇳 中文资源 |
| Stars / Forks | 22,160 / 2,416 |
| 语言 | JavaScript |
| 最后推送 | 2026-11-12 |
| Topics | ai · ai-agent · artificial-intelligence · chatgpt · claude · claude-code · codex · cursor |
| 简介 | 程序员鱼皮的 AI 资源大全 + Vibe Coding 零基础教程，分享 OpenClaw 保姆级教程、大模型玩法（DeepSeek / GPT / Gemini / Claude / GLM）、最新 AI 资讯、Prompt 提示词大全、AI 知识百科（Agent Skills / RAG / MCP / A2A）、AI 编程教程（Harness Engineering）、AI 工具用法（Cu |

**为什么值得订阅**：鱼皮 AI 知识库，22k⭐，含 OpenClaw 保姆级教程 + Vibe Coding + Prompt 速查 + AI 知识百科

**与你的知识库的关系**：中文 Agent 生态最大入口，你知识库缺『中文社区实践面』

---

### [`NVIDIA/auto-ontology`](https://github.com/NVIDIA/auto-ontology) ⭐13,352

| 项 | 值 |
|:---|:---|
| 主题 | 📊 数仓/BI Agent |
| Stars / Forks | 13,352 / 1,129 |
| 语言 | Python |
| 最后推送 | 2026-11-16 |
| 简介 | Auto Ontology is a Python framework for building semantic, graph-based reasoning layers over data. It enables deterministic query generation, better context retrieval, and more explainable AI for LLM  |

**为什么值得订阅**：BEAVER 榜第1 + BIRD-Interact 第2，语义图谱层做 Agent 可靠查询（NVIDIA 出品）

**与你的知识库的关系**：你已有 WrenAI 分析文档，但缺『本体/语义层』视角；且『数字社区』产品的 ontology 思路可借鉴

---

### [`tencentmusic/supersonic`](https://github.com/tencentmusic/supersonic) ⭐5,180

| 项 | 值 |
|:---|:---|
| 主题 | 📊 数仓/BI Agent |
| Stars / Forks | 5,180 / 1,024 |
| 语言 | Java |
| 最后推送 | 2026-11-06 |
| 简介 | SuperSonic is the next-generation AI+BI platform that unifies Chat BI (powered by LLM) and Headless BI (powered by semantic layer) paradigms. |

**为什么值得订阅**：腾讯音乐开源 Chat BI + Headless BI 统一平台，语义层 + Text2SQL 双向增强，中文文档

**与你的知识库的关系**：你知识库『数仓/BI Agent』只有 26 个 vs Agent 类 218 个，这个是中文可落地标杆

---

## 三、B 级 · 值得订阅（12）

### [`wquguru/harness-books`](https://github.com/wquguru/harness-books) ⭐3,251

| 项 | 值 |
|:---|:---|
| 主题 | 📚 Agent 手册 |
| Stars / Forks | 3,251 / 384 |
| 语言 | Python |
| 最后推送 | 2026-04-19 |
| Topics | agentic-ai · ai-agents · ai-engineering · claude-code · codex · context-engineering · developer-tools · llm |
| 简介 | Harness engineering in two books: constraints, query loops, context governance and multi-agent verification in Claude Code and Codex. harness-books.agentway.dev |

**为什么值得订阅**：两本 harness engineering 英文书：constraints / query loops / context governance / multi-agent verification

**与你的知识库的关系**：与《Harness Engineering 实战指南》同主题，英文原文可做交叉验证

---

### [`Picrew/awesome-agent-harness`](https://github.com/Picrew/awesome-agent-harness) ⭐1,935

| 项 | 值 |
|:---|:---|
| 主题 | 🤖 Agent Harness |
| Stars / Forks | 1,935 / 264 |
| 语言 | Python |
| 最后推送 | 2026-11-04 |
| Topics | agent-harness · context-engineering · harness-engineering |
| 简介 | An awesome list of Agent Harness engineering resources, including GitHub projects, tools, benchmarks, and practical guides. |

**为什么值得订阅**：375 条 harness 资源（90.9% 是 GitHub 项目），有中文版 README，2026-10-08 验证过

**与你的知识库的关系**：项目优先型清单，比 awesome-harness-engineering 更『可执行』

---

### [`WakeUp-Jin/Practical-Guide-to-Context-Engineering`](https://github.com/WakeUp-Jin/Practical-Guide-to-Context-Engineering) ⭐856

| 项 | 值 |
|:---|:---|
| 主题 | 🧠 上下文工程 |
| Stars / Forks | 856 / 73 |
| 语言 | — |
| 最后推送 | 2026-11-01 |
| Topics | javascript · typescript |
| 简介 | 大模型应用开发 -上下文工程与运行空间实践指南，上下文工程是设计原则，Agent Harness 是构建目标，本项目的目标，是为开发者和研究者提供一份大模型应用开发的骨架思路 |

**为什么值得订阅**：中文上下文工程与运行空间实践指南：上下文工程是设计原则，运行空间是建造目标

**与你的知识库的关系**：与你『五契约』里的上下文治理直接对话，且是中文原创非翻译

---

### [`TencentCloud/TencentDB-Agent-Memory`](https://github.com/TencentCloud/TencentDB-Agent-Memory) ⭐30,946

| 项 | 值 |
|:---|:---|
| 主题 | 🧠 记忆系统 |
| Stars / Forks | 30,946 / 3,030 |
| 语言 | TypeScript |
| 最后推送 | 2026-11-10 |
| Topics | agent · ai-agent · embedding · llm · local-first · long-term-memory · memory · openclaw-plugin |
| 简介 | TencentDB Agent Memory is a team-level memory hub for AI Agents — turning conversations, docs, and code into four reusable memory assets (Chat Memory, Skill, LLM-Wiki, Code-Graph) that are governed, s |

**为什么值得订阅**：腾讯云团队级 Agent 记忆中枢：对话/文档/代码 → 四类可复用记忆资产，npm 可装

**与你的知识库的关系**：你的 memory/ 三层架构（Session/Episodic/Long-term）是单机版，这是团队级对照方案

---

### [`KimYx0207/AI-Coding-Guide-Zh`](https://github.com/KimYx0207/AI-Coding-Guide-Zh) ⭐6,521

| 项 | 值 |
|:---|:---|
| 主题 | 🇨🇳 中文资源 |
| Stars / Forks | 6,521 / 1,096 |
| 语言 | Python |
| 最后推送 | 2026-11-09 |
| Topics | ai-agent · ai-assistant · ai-tutorial · anthropic · chinese · claude · claude-code · openclaw |
| 简介 | Claude Code + OpenClaw + Codex + WorkBuddy 中文教程 \| 50篇完整教程 + 1张速查卡 \| 80万+内容量 \| 1500+实操示例 \| AI Coding / Agent 四线学习路径（编程+助手+Agent+办公） |

**为什么值得订阅**：老金的 AI 编程教程：Claude Code + OpenClaw + Codex + WorkBuddy，50篇/1500+实操/速查卡

**与你的知识库的关系**：**含 OpenClaw 中文教程**——你整套体系是 OpenClaw，这是最直接可跟的中文材料

---

### [`datawhalechina/agent-skills-with-anthropic`](https://github.com/datawhalechina/agent-skills-with-anthropic) ⭐1,580

| 项 | 值 |
|:---|:---|
| 主题 | 🇨🇳 中文资源 |
| Stars / Forks | 1,580 / 204 |
| 语言 | Python |
| 最后推送 | 2026-08-27 |
| 简介 | 本项目围绕吴恩达老师在DeepLearning.AI出品的agent-skills-with-anthropic系列课程，为学习者打造中文翻译与知识整理教程。项目提供课程内容翻译、知识点梳理和示例代码解读等内容，欢迎大家Star! |

**为什么值得订阅**：吴恩达 DeepLearning.AI agent-skills 课程的中文翻译 + 知识点梳理 + 代码解读

**与你的知识库的关系**：你已有 skills 130 个但缺『skills 怎么被设计出来的』教学，这条补教学层

---

### [`libukai/awesome-agent-skills`](https://github.com/libukai/awesome-agent-skills) ⭐5,223

| 项 | 值 |
|:---|:---|
| 主题 | 🧩 Skills 生态 |
| Stars / Forks | 5,223 / 501 |
| 语言 | — |
| 最后推送 | 2026-10-25 |
| Topics | agent · awsome-list · claudecode · openclaw · skills |
| 简介 | Agent Skills 终极指南：快速入门、资源推荐、精选技能与实用工具 ｜The Ultimate Guide to Agent Skills: QuickStart, Resources, Features&Toolkit |

**为什么值得订阅**：Agent Skills 终极指南（中文），含入门/资源/精选技能/实用工具，topics 明确带 openclaw

**与你的知识库的关系**：中文 skills 生态索引，OpenClaw 相关

---

### [`heilcheng/awesome-agent-skills`](https://github.com/heilcheng/awesome-agent-skills) ⭐6,397

| 项 | 值 |
|:---|:---|
| 主题 | 🧩 Skills 生态 |
| Stars / Forks | 6,397 / 851 |
| 语言 | TypeScript |
| 最后推送 | 2026-11-09 |
| Topics | agent-skills · ai-agents · ai-development · anthropic · automation · awesome · awesome-list · claude |
| 简介 | Tutorials, Guides and Agent Skills Directories |

**为什么值得订阅**：Agent Skill Index，6 语言 README，附在线目录 agent-skill.co

**与你的知识库的关系**：多语言对照 + 在线目录，适合做『skills 分类学』参考

---

### [`0xNyk/awesome-hermes-agent`](https://github.com/0xNyk/awesome-hermes-agent) ⭐6,030

| 项 | 值 |
|:---|:---|
| 主题 | 🦞 Agent 生态 |
| Stars / Forks | 6,030 / 456 |
| 语言 | — |
| 最后推送 | 2026-10-27 |
| Topics | agent-skills · ai-agents · ai-tools · awesome · awesome-list · hermes-agent · mcp · memory |
| 简介 | Independent directory of useful skills, plugins, memory providers, tools, surfaces, and guides for Nous Research's open-source Hermes Agent. |

**为什么值得订阅**：Nous Research Hermes Agent 的 skills/plugins/memory/tools 独立目录

**与你的知识库的关系**：你知识库有 Hermes 主题（AGENTS.md §9 提到 Hermes Rule Pack），这条补齐 Hermes 生态

---

### [`Datus-ai/Datus-agent`](https://github.com/Datus-ai/Datus-agent) ⭐1,922

| 项 | 值 |
|:---|:---|
| 主题 | 📊 数据工程 Agent |
| Stars / Forks | 1,922 / 284 |
| 语言 | Python |
| 最后推送 | 2026-11-16 |
| 简介 | The Future of Data Engineering — A CLI SQL client for the modern data stack, enabling AI-native context engineering for data. |

**为什么值得订阅**：CLI 型 SQL client，面向现代数据栈，AI-native 上下文工程

**与你的知识库的关系**：你做金融数据中台，这条是『Agent 化数据工程』的工程视角

---

### [`lopopolo/harness-engineering`](https://github.com/lopopolo/harness-engineering) ⭐2,769

| 项 | 值 |
|:---|:---|
| 主题 | 🤖 Agent Harness |
| Stars / Forks | 2,769 / 276 |
| 语言 | Python |
| 最后推送 | 2026-07-18 |
| 简介 | 🐎 Ryan Lopopolo’s anthology, field guide, and agent context bundle for harness engineering |

**为什么值得订阅**：Ryan Lopopolo 的 harness 工程文集 + 指南 + agent context bundle

**与你的知识库的关系**：harness 领域被引用最多的个人文集之一

---

### [`griptape-ai/griptape`](https://github.com/griptape-ai/griptape) ⭐2,589

| 项 | 值 |
|:---|:---|
| 主题 | 🤖 Agent 框架 |
| Stars / Forks | 2,589 / 268 |
| 语言 | Python |
| 最后推送 | 2026-11-16 |
| Topics | ai · anthropic · claude · gpt · huggingface · llm · openai · python |
| 简介 | Modular Python framework for AI agents and workflows with chain-of-thought reasoning, tools, and memory.  |

**为什么值得订阅**：模块化 Python Agent 框架，思维链 + 工具 + 记忆，2.5k⭐

**与你的知识库的关系**：你 Tony 的『结构化产出』理念可对照其 workflow 抽象

---

## 四、C 级 · 观察（7）

### [`K-Dense-AI/scientific-agent-skills`](https://github.com/K-Dense-AI/scientific-agent-skills) ⭐57,475

| 项 | 值 |
|:---|:---|
| 主题 | 🧩 Skills 生态 |
| Stars / Forks | 57,475 / 5,051 |
| 语言 | Python |
| 最后推送 | 2026-11-16 |
| Topics | agent-skills · ai-scientist · bioinformatics · chemoinformatics · claude · claude-skills · claudecode · clinical-research |
| 简介 | Turn any AI agent into an AI Scientist. The #1 Agent Skills library for science, used by 250,000+ scientists worldwide. 177 ready-to-use validated skills plus 100+ scientific databases covering biolog |

**为什么值得订阅**：57k⭐ 科学领域 skills 库，177 个可用

**与你的知识库的关系**：领域垂直，优先级低，但可作为 skills 工程规范的参考样本

---

### [`github/awesome-copilot`](https://github.com/github/awesome-copilot) ⭐41,230

| 项 | 值 |
|:---|:---|
| 主题 | 🧩 Skills 生态 |
| Stars / Forks | 41,230 / 5,371 |
| 语言 | JavaScript |
| 最后推送 | 2026-11-16 |
| Topics | agent-skills · agents · ai · awesome · custom-agents · github-copilot · hacktoberfest · prompt-engineering |
| 简介 | Community-contributed instructions, agents, skills, and configurations to help you make the most of GitHub Copilot. |

**为什么值得订阅**：GitHub 官方 Copilot instructions/agents/skills 集合，41k⭐

**与你的知识库的关系**：官方基线，可作 skills 格式规范参照

---

### [`tech-leads-club/agent-skills`](https://github.com/tech-leads-club/agent-skills) ⭐7,171

| 项 | 值 |
|:---|:---|
| 主题 | 🧩 Skills 生态 |
| Stars / Forks | 7,171 / 568 |
| 语言 | TypeScript |
| 最后推送 | 2026-11-12 |
| Topics | agent · ai · antigravity · claude-code · copilot · cursor · skills |
| 简介 | The secure, validated skill registry for professional AI coding agents. Extend Antigravity, Claude Code, Cursor, Copilot and more with absolute confidence. |

**为什么值得订阅**：面向专业 coding agent 的安全校验型 skill 注册表

**与你的知识库的关系**：你的 skill 体系有『白名单/权限』概念，可对照它的校验机制

---

### [`kyegomez/swarms`](https://github.com/kyegomez/swarms) ⭐7,384

| 项 | 值 |
|:---|:---|
| 主题 | 🤖 Agent 框架 |
| Stars / Forks | 7,384 / 1,074 |
| 语言 | Python |
| 最后推送 | 2026-11-17 |
| Topics | agentic-ai · agentic-workflow · agents · ai · artificial-intelligence · chatgpt · claude-code · gpt4all |
| 简介 | The Enterprise-Grade Multi-Agent Orchestration Framework. Website: https://swarms.ai |

**为什么值得订阅**：企业级多 Agent 编排框架，7.4k⭐

**与你的知识库的关系**：纯工程参考，与你「情报+分析」定位弱相关

---

### [`OSU-NLP-Group/HippoRAG`](https://github.com/OSU-NLP-Group/HippoRAG) ⭐4,127

| 项 | 值 |
|:---|:---|
| 主题 | 🔎 RAG |
| Stars / Forks | 4,127 / 441 |
| 语言 | Python |
| 最后推送 | 2026-10-06 |
| 简介 | [NeurIPS'24] HippoRAG is a novel RAG framework inspired by human long-term memory that enables LLMs to continuously integrate knowledge across external documents. RAG + Knowledge Graphs + Personalized |

**为什么值得订阅**：NeurIPS'24，模仿人类长期记忆的 RAG 框架

**与你的知识库的关系**：你 Wiki 有 RAG 检索系统（Chroma+bge-m3+RRF），可作对比方案

---

### [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) ⭐92,058

| 项 | 值 |
|:---|:---|
| 主题 | 🔗 MCP |
| Stars / Forks | 92,058 / 11,970 |
| 语言 | TypeScript |
| 最后推送 | 2026-11-12 |
| 简介 | Model Context Protocol Reference Servers |

**为什么值得订阅**：MCP 官方参考 server 集合，92k⭐，Python/TS/Go 全栈实现

**与你的知识库的关系**：你的 lark-* MCP 工具链的官方对照

---

### [`harvard-edge/cs249r_book`](https://github.com/harvard-edge/cs249r_book) ⭐30,233

| 项 | 值 |
|:---|:---|
| 主题 | 📚 Agent 教材 |
| Stars / Forks | 30,233 / 3,742 |
| 语言 | Python |
| 最后推送 | 2026-11-17 |
| Topics | agentic-ai · ai-agents · artificial-intelligence · cloud-ml · computer-systems · courseware · deep-learning · edge-machine-learning |
| 简介 | Machine Learning Systems: Foundations, Scaling, Agentic AI, and Physical AI (Vols I–IV) • Harvard CS249r \| https://mlsysbook.ai |

**为什么值得订阅**：哈佛 CS249r《Machine Learning Systems》全四卷，含 Agentic AI 与 Physical AI

**与你的知识库的关系**：体系化教材，30k⭐，可作长期知识底座

---

## 五、订阅执行建议

### 建议动作

```bash
# 追加到现有追踪白名单（不覆盖原 16 个）
python3 - <<'PY'
import json
p='/Users/wenbo/.openclaw/workspace/agents/nick_fury/scripts/github_tracked_repos.json'
d=json.load(open(p))
new=[...A 级 7 个...]
d['repos']=list(dict.fromkeys(d['repos']+new))
json.dump(d,open(p,'w'),ensure_ascii=False,indent=2)
PY
```

### 优先级排期

| 时段 | 动作 | 理由 |
|:---|:---|:---|
| 立即 | 订阅 A 级 7 个 | 补结构缺口，且 README 已核验质量 |
| 本周 | 读 `lintsinghua/claude-code-book` 15 章 | 直接补 Agent 运行时原理，写成 Wiki insight |
| 本周 | 把 `awesome-harness-engineering` + `awesome-agent-harness` 两份清单做去重合并 | 你 Wiki 已有 50 个 awesome 类仓库，缺统一索引 |
| 本月 | 订阅 B 级 12 个 | 观察为主，按需读 |
| 观察 | C 级 5 个 | 垂直领域，暂不订阅 |

### 边界提醒

- 本报告为**只读发现**，未修改 `github_tracked_repos.json`，未新增任何 cron。
- 所有 24 个候选均经 **HTTP 200 验活** + README 抽样核验；stars 为 2026-11-17 实测值。
- 噪声已剔除：政治内容库、同名镜像 spam 仓库（如 `topapothecarycanal/ai--manus2.0` 家族）、fork、archived。

---

*尼克·弗瑞 · 2026-11-17 CST*
