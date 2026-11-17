---
title: GITHUB REPOS INVENTORY 20261117
author: 尼克·弗瑞 🕵️
product_domain: PD-SOURCE
doc_type: 其他
tags: [github, sources, inventory, agent]
date: 2026-11-17
---

# GitHub 仓库知识库全景盘点（2026-11-17）

> **生成时间**：2026-11-17 10:03 CST
> **维护者**：尼克·弗瑞 🕵️
> **数据源**：全量 grep 实测（3 个知识源）+ GitHub GraphQL API 批量元数据（`gh` 已认证）
> **方法**：`grep -rhoIE 'github.com/owner/repo'` 全量扫描 → 去重 → GraphQL 批量查询（20/批）→ 主题分类

---

## 一、概览

| 指标 | 值 |
|:---|---|
| 唯一 GitHub 仓库引用（原始）| **987** |
| 去重后 canonical 仓库 | **874** |
| Wiki 内引用总次数 | **1826** |
| 知识源覆盖 | Wiki 303 · AgentOutput 630 · Workspace 284 |
| ⭐ ≥10k stars | **304** |
| ⭐ ≥1k stars | 468 |
| ⭐ ≥100 stars | 669 |
| 已归档（archived）| 35 |
| 仅为 fork（原仓库已删/私有）| 13 |
| 已改名/转移（引用名≠现名）| 72 |
| 无法解析引用（占位/SHA/失效）| **68**（其中确认改名 12 · 已删除或私有 56）|

### 主题分布

| 主题 | 仓库数 | stars 合计 |
|:---|---:|---:|
| 🗂 其他 / 通用工具 | 302 | 4,694,866 |
| 🌐 Web / 前端 / UI | 185 | 4,378,100 |
| 🤖 Agent 框架 / 编排 | 127 | 5,537,981 |
| 🧠 记忆 / 上下文 / Skills | 62 | 2,542,507 |
| 📚 教程 / 书籍 / 学习 | 50 | 4,690,054 |
| 📰 RSS / 信息获取 | 30 | 709,569 |
| 🧪 测试 / 评测 / 可观测 | 29 | 1,049,603 |
| 📊 数据 / BI / 数仓 | 26 | 528,812 |
| 🤖 模型 / 推理 / 训练 | 26 | 960,249 |
| 🛠 DevOps / 基础设施 | 21 | 775,149 |
| 🔐 安全 / 隐私 / 逆向 | 16 | 695,614 |

### 语言分布 TOP10

| 语言 | 仓库数 |
|:---|---:|
| JavaScript | 281 |
| Python | 179 |
| TypeScript | 163 |
| 未标注 | 78 |
| C | 27 |
| Go | 24 |
| Shell | 21 |
| Rust | 16 |
| HTML | 14 |
| Jupyter Notebook | 13 |

### ⚠️ 高频引用 TOP 25 —— **口径已修正（2026-11-17 11:10）**

> **重要更正**：下表的"次数"是 **Wiki 全量 grep 命中数**，包含 **124 个自动生成的
> `wiki/sources/github/github_tracking_*.md` 每日追踪报告**（cron 每日 01:30 生成同一批 16 个白名单仓库）。
> 这会**严重虚高**"知识依赖密度"。
>
> **真实的策展内容层**（insights/topics/entities/concepts + 最佳实践 + AgentOutput 工作文档，
> 剔除自动生成文件与 RSS 原文归档）：**151 个 unique 仓库 / 253 次引用**。
> 例：`langchain-ai/langgraph` 全量 126 次 → **策展层仅 2 次**。
>
> 依赖密度分析请以策展层为准（详见 lesson L-72.1）。


| # | 仓库 | 次数 | ⭐ Stars |
|:---:|:---|---:|---:|
| 1 | [Canner/WrenAI](https://github.com/Canner/WrenAI) | 127 | 18,306 |
| 2 | [datahub-project/datahub](https://github.com/datahub-project/datahub) | 124 | 12,990 |
| 3 | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 124 | 45,039 |
| 4 | [airbytehq/airbyte](https://github.com/airbytehq/airbyte) | 123 | 22,399 |
| 5 | [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | 123 | 135,373 |
| 6 | [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | 123 | 149,715 |
| 7 | [openai/openai-cookbook](https://github.com/openai/openai-cookbook) | 123 | 77,199 |
| 8 | [vllm-project/vllm](https://github.com/vllm-project/vllm) | 123 | 97,055 |
| 9 | [anthropics/claude-code](https://github.com/anthropics/claude-code) | 121 | 155,931 |
| 10 | [TecharoHQ/anubis](https://github.com/TecharoHQ/anubis) | 99 | 24,208 |
| 11 | [bojieli/ai-agent-book](https://github.com/bojieli/ai-agent-book) | 99 | 58,378 |
| 12 | [chardet/chardet](https://github.com/chardet/chardet) | 14 | 2,686 |
| 13 | [prometheus/blackbox_exporter](https://github.com/prometheus/blackbox_exporter) | 14 | 5,946 |
| 14 | [antirez/redis](https://github.com/antirez/redis) | 13 | 170 |
| 15 | [dbt-labs/dbt](https://github.com/dbt-labs/dbt) | 11 | 14,175 |
| 16 | [OpenDCAI/AgentFlow](https://github.com/OpenDCAI/AgentFlow) | 9 | 144 |
| 17 | [simonw/research](https://github.com/simonw/research) | 9 | 804 |
| 18 | [simonw/present](https://github.com/simonw/present) | 6 | 102 |
| 19 | [simonw/tools](https://github.com/simonw/tools) | 6 | 1,933 |
| 20 | [HKUSTDial/NL2SQL_Handbook](https://github.com/HKUSTDial/NL2SQL_Handbook) | 5 | 1,634 |
| 21 | [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | 5 | 85,408 |
| 22 | [danielguidid/delivery-industry-growth-analytics](https://github.com/danielguidid/delivery-industry-growth-analytics) | 5 | 1 |
| 23 | [simonw/showboat](https://github.com/simonw/showboat) | 5 | 1,256 |
| 24 | [trieu/leo-cdp-framework](https://github.com/trieu/leo-cdp-framework) | 5 | 16 |
| 25 | [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | 4 | 55,443 |

---

## 二、分类明细

### 🗂 其他 / 通用工具（302 个）

| 仓库 | ⭐ | 语言 | 简介 | 出现于 |
|:---|---:|:---|:---|:---|
| [public-apis/public-apis](https://github.com/public-apis/public-apis) | 499,632 | Python | A collective list of free APIs | W |
| [openclaw/openclaw](https://github.com/openclaw/openclaw) | 394,602 | TypeScript | The AI that really does things. Any OS. Any Platform. The lobster way. 🦞 | A·W |
| [torvalds/linux](https://github.com/torvalds/linux) | 255,944 | C | Linux kernel source tree | W |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | 227,338 | TypeScript | The open source coding agent. | W |
| [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | 208,433 | Python | A feature-rich command-line audio/video downloader | W |
| [jackfrued/Python-100-Days](https://github.com/jackfrued/Python-100-Days) | 187,869 | Jupyter Notebook | Python - 100天从新手到大师 | W |
| [jlevy/the-art-of-command-line](https://github.com/jlevy/the-art-of-command-line) | 162,781 | — | Master the command line, in one page | W |
| [github/spec-kit](https://github.com/github/spec-kit) | 150,122 | Python | 💫 Toolkit to help you get started with SDD or any other process! | W |
| [garrytan/gstack](https://github.com/garrytan/gstack) | 141,822 | TypeScript | Use Garry Tan's exact Claude Code setup: 23 opinionated tools that serve as CEO, Designer, Eng Manager, Releas… | W |
| [ytdl-org/youtube-dl](https://github.com/ytdl-org/youtube-dl) | 141,584 | Python | Command-line program to download videos from YouTube.com and other video sites | W |
| [golang/go](https://github.com/golang/go) | 139,976 | Go | The Go programming language | W |
| [openai/codex](https://github.com/openai/codex) | 135,543 | Rust | Lightweight coding agent that runs in your terminal | W |
| [nodejs/node](https://github.com/nodejs/node) | 123,754 | JavaScript | Node.js JavaScript runtime ✨🐢🚀✨ | A |
| [microsoft/TypeScript](https://github.com/microsoft/TypeScript) | 111,835 | Go | TypeScript is a superset of JavaScript that compiles to clean JavaScript output. | A |
| [microsoft/terminal](https://github.com/microsoft/terminal) | 105,402 | C++ | The new Windows Terminal and the original Windows console host, all in the same place! | W·W |
| [deepseek-ai/DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3) | 104,852 | Python |  | W |
| [deepseek-ai/DeepSeek-R1](https://github.com/deepseek-ai/DeepSeek-R1) | 92,037 | — |  | W |
| [mermaid-js/mermaid](https://github.com/mermaid-js/mermaid) | 91,127 | TypeScript | Generation of diagrams like flowcharts or sequence diagrams from text in a similar manner as markdown | A·W |
| [python/cpython](https://github.com/python/cpython) | 78,274 | Python | The Python programming language | A·W |
| [Eugeny/tabby](https://github.com/Eugeny/tabby) | 75,457 | TypeScript | A terminal for a more modern age | W |
| [twitter/the-algorithm](https://github.com/twitter/the-algorithm) | 74,086 | Scala | Source code for the X Recommendation Algorithm | W |
| [docling-project/docling](https://github.com/docling-project/docling) | 70,669 | Python | Get your documents ready for gen AI | W |
| [chartjs/Chart.js](https://github.com/chartjs/Chart.js) | 67,801 | JavaScript | Simple HTML5 Charts using the <canvas> tag | A·W |
| [virattt/ai-hedge-fund](https://github.com/virattt/ai-hedge-fund) | 64,711 | Python | An AI Hedge Fund Team | W |
| [1c7/chinese-independent-developer](https://github.com/1c7/chinese-independent-developer) | 62,139 | — | 👩🏿‍💻👨🏾‍💻👩🏼‍💻👨🏽‍💻👩🏻‍💻中国独立开发者项目列表 -- 分享大家都在做什么 | W |
| [tmux/tmux](https://github.com/tmux/tmux) | 50,416 | C | tmux source code | A·W |
| [babel/babel](https://github.com/babel/babel) | 44,064 | TypeScript | 🐠 Babel is a compiler for writing next generation JavaScript. | A |
| [anthropics/financial-services](https://github.com/anthropics/financial-services) | 41,346 | Python |  | W |
| [markedjs/marked](https://github.com/markedjs/marked) | 37,306 | TypeScript | A markdown parser and compiler. Built for speed. | A·W |
| [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | 36,315 | Python | Open source repository of plugins primarily intended for knowledge workers to use in Claude Cowork | W |
| [nodejs/node-v0.x-archive](https://github.com/nodejs/node-v0.x-archive) | 34,257 | — | Moved to https://github.com/nodejs/node | A |
| [garrytan/gbrain](https://github.com/garrytan/gbrain) | 33,158 | TypeScript | Garry's Opinionated OpenClaw/Hermes Agent Brain | W |
| [gulpjs/gulp](https://github.com/gulpjs/gulp) | 32,916 | JavaScript | A toolkit to automate & enhance your workflow | A |
| [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | 31,337 | Python | The batteries-included agent harness. | A·W |
| [rollup/rollup](https://github.com/rollup/rollup) | 26,308 | JavaScript | Next-generation ES module bundler | A |
| [request/request](https://github.com/request/request) | 25,477 | JavaScript | 🏊🏾 Simplified HTTP request client. | A |
| [highlightjs/highlight.js](https://github.com/highlightjs/highlight.js) | 25,017 | JavaScript | JavaScript syntax highlighter with language auto-detection and zero dependencies. | A·W |
| [winstonjs/winston](https://github.com/winstonjs/winston) | 24,526 | JavaScript | A logger for just about everything. | A |
| [semantic-release/semantic-release](https://github.com/semantic-release/semantic-release) | 24,178 | JavaScript | 📦🚀 Fully automated version management and package publishing | A |
| [super-productivity/super-productivity](https://github.com/super-productivity/super-productivity) | 23,745 | TypeScript | Super Productivity is an advanced todo list app with integrated Timeboxing and time tracking capabilities. It … | A·W |
| [chalk/chalk](https://github.com/chalk/chalk) | 23,341 | JavaScript | 🖍 Terminal string styling done right | A |
| [2025Emma/vibe-coding-cn](https://github.com/2025Emma/vibe-coding-cn) | 23,171 | Python |  | A·W |
| [yoheinakajima/babyagi](https://github.com/yoheinakajima/babyagi) | 22,360 | Python |  | W |
| [andrewyng/openworker](https://github.com/andrewyng/openworker) | 19,394 | Python |  | W |
| [JedWatson/classnames](https://github.com/JedWatson/classnames) | 17,773 | JavaScript | A simple javascript utility for conditionally joining classNames together | A |
| [microsoft/data-formulator](https://github.com/microsoft/data-formulator) | 17,684 | Python | 🪄 Data Formulator is an interactive AI-powered data analysis system makes it easy to connect, explore and visu… | W·W |
| [tc39/ecma262](https://github.com/tc39/ecma262) | 15,707 | HTML | Status, process, and documents for ECMA-262 | A |
| [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli) | 15,251 | TypeScript | CLI for common Playwright actions. Record and generate Playwright code, inspect selectors and take screenshots… | W |
| [openzfs/zfs](https://github.com/openzfs/zfs) | 12,565 | C | OpenZFS on Linux and FreeBSD | W |
| [node-fetch/node-fetch](https://github.com/node-fetch/node-fetch) | 8,846 | JavaScript | A light-weight module that brings the Fetch API to Node.js | A |
| [j178/prek](https://github.com/j178/prek) | 8,807 | Rust | ⚡ A fast Git hook manager written in Rust, designed as a drop-in alternative to pre-commit, reimagined. | W |
| [isaacs/node-glob](https://github.com/isaacs/node-glob) | 8,711 | TypeScript | glob functionality for node.js |  |
| [douglascrockford/JSON-js](https://github.com/douglascrockford/JSON-js) | 8,710 | JavaScript | JSON in JavaScript | A |
| [antirez/disque](https://github.com/antirez/disque) | 8,075 | C | Disque is a distributed message broker | W |
| [conventional-changelog/standard-version](https://github.com/conventional-changelog/standard-version) | 7,986 | JavaScript | :trophy: Automate versioning and CHANGELOG generation, with semver.org and conventionalcommits.org | A |
| [umdjs/umd](https://github.com/umdjs/umd) | 7,434 | JavaScript | UMD (Universal Module Definition) patterns for JavaScript modules that work everywhere. | A |
| [stefanpenner/es6-promise](https://github.com/stefanpenner/es6-promise) | 7,246 | JavaScript | A polyfill for ES6-style Promises | A |
| [json5/json5](https://github.com/json5/json5) | 7,181 | JavaScript | JSON5 — JSON for Humans | A |
| [ai/size-limit](https://github.com/ai/size-limit) | 7,051 | JavaScript | Calculate the real cost to run your JS app or lib to keep good performance. Show error in pull request if the … | A |
| [olivierlacan/keep-a-changelog](https://github.com/olivierlacan/keep-a-changelog) | 6,758 | Haml | If you build software, keep a changelog. | A |
| [expressjs/cors](https://github.com/expressjs/cors) | 6,197 | JavaScript | Node.js CORS middleware | A |
| [libfuse/libfuse](https://github.com/libfuse/libfuse) | 6,181 | C | The reference implementation of the Linux FUSE (Filesystem in Userspace) interface | W |
| [isaacs/node-lru-cache](https://github.com/isaacs/node-lru-cache) | 5,918 | JavaScript | A fast cache that automatically deletes the least recently used items |  |
| [tummychow/git-absorb](https://github.com/tummychow/git-absorb) | 5,763 | Rust | git commit --fixup, but automatic | W |
| [vercel/ms](https://github.com/vercel/ms) | 5,565 | TypeScript | Tiny millisecond conversion utility | A |
| [expressjs/body-parser](https://github.com/expressjs/body-parser) | 5,503 | JavaScript | Node.js body parsing middleware | A |
| [npm/node-semver](https://github.com/npm/node-semver) | 5,475 | JavaScript | The semver parser for node (the one npm uses) | A |
| [estree/estree](https://github.com/estree/estree) | 5,438 | — | The ESTree Spec | A |
| [expressjs/expressjs.com](https://github.com/expressjs/expressjs.com) | 5,371 | MDX | The Express.js Website | A |
| [martanne/vis](https://github.com/martanne/vis) | 5,292 | C | A vi-like editor based on Plan 9's structural regular expressions | W |
| [nodejs/Release](https://github.com/nodejs/Release) | 4,396 | JavaScript | Node.js Release Working Group | A |
| [antirez/linenoise](https://github.com/antirez/linenoise) | 4,372 | C | A small self-contained alternative to readline and libedit | W |
| [inikulin/parse5](https://github.com/inikulin/parse5) | 3,942 | TypeScript | HTML parsing/serialization toolset for Node.js. WHATWG HTML Living Standard (aka HTML5)-compliant. | A |
| [emacs-evil/evil](https://github.com/emacs-evil/evil) | 3,872 | Emacs Lisp | The extensible vi layer for Emacs. | W |
| [rollup/plugins](https://github.com/rollup/plugins) | 3,759 | JavaScript | 🍣  The one-stop shop for official Rollup plugins | A |
| [mozilla/source-map](https://github.com/mozilla/source-map) | 3,724 | JavaScript | Consume and generate source maps. | A |
| [tamnd/kage](https://github.com/tamnd/kage) | 3,549 | Go | Shadow any website for offline viewing, with the JavaScript stripped out | W |
| [isaacs/minimatch](https://github.com/isaacs/minimatch) | 3,532 | JavaScript | a glob matcher in javascript | A |
| [babel/babel-preset-env](https://github.com/babel/babel-preset-env) | 3,474 | JavaScript | PSA: this repo has been moved into babel/babel --> | A |
| [ResearAI/DeepScientist](https://github.com/ResearAI/DeepScientist) | 3,418 | TypeScript | Now, Stronger AI Pushes Frontiers, Stronger Our Shared Future. | W |
| [WecomTeam/wecom-cli](https://github.com/WecomTeam/wecom-cli) | 3,338 | Rust | 企业微信开放平台命令行工具 — 让人类和 AI Agent 都能在终端中操作企业微信 | W·W |
| [joyent/libuv](https://github.com/joyent/libuv) | 3,239 | C | Go to | W |
| [stanford-cs336/assignment1-basics](https://github.com/stanford-cs336/assignment1-basics) | 3,190 | Python | Student version of Assignment 1 for Stanford CS336 - Language Modeling From Scratch | W |
| [pillarjs/iconv-lite](https://github.com/pillarjs/iconv-lite) | 3,186 | TypeScript | Convert character encodings in pure javascript. | A |
| [Rich-Harris/magic-string](https://github.com/Rich-Harris/magic-string) | 2,783 | TypeScript | Manipulate strings like a wizard | A |
| [chardet/chardet](https://github.com/chardet/chardet) | 2,686 | Python | Python character encoding detector | W |
| [broofa/mime](https://github.com/broofa/mime) | 2,359 | TypeScript | Mime types for JavaScript | A |
| [Teradata/covalent](https://github.com/Teradata/covalent) | 2,223 | TypeScript | Covalent - A Design System for Teradata | A |
| [taylorhakes/fecha](https://github.com/taylorhakes/fecha) | 2,066 | JavaScript | Lightweight and simple JS date formatting and parsing | A |
| [jplag/JPlag](https://github.com/jplag/JPlag) | 2,012 | Java | State-of-the-Art Source Code Plagiarism & Collusion Detection. Check for plagiarism in a set of programs. | W |
| [tc39/proposal-dynamic-import](https://github.com/tc39/proposal-dynamic-import) | 1,867 | HTML | import() proposal for JavaScript | A |
| [expressjs/generator](https://github.com/expressjs/generator) | 1,850 | JavaScript | Express' application generator | A |
| [babel/babylon](https://github.com/babel/babylon) | 1,702 | JavaScript | PSA: moved into babel/babel as @babel/parser --> | A |
| [jshttp/http-errors](https://github.com/jshttp/http-errors) | 1,560 | JavaScript | Create HTTP Errors | A |
| [tc39/proposal-object-rest-spread](https://github.com/tc39/proposal-object-rest-spread) | 1,484 | HTML | Rest/Spread Properties for ECMAScript | A |
| [jshttp/mime-types](https://github.com/jshttp/mime-types) | 1,480 | JavaScript | The ultimate javascript content-type utility. | A |
| [expressjs/serve-static](https://github.com/expressjs/serve-static) | 1,423 | JavaScript | Serve static files | A |
| [mrsteele/dotenv-webpack](https://github.com/mrsteele/dotenv-webpack) | 1,294 | JavaScript | A secure webpack plugin that supports dotenv and other environment variables and only exposes what you choose … | A |
| [ryokun6/ryos](https://github.com/ryokun6/ryos) | 1,293 | TypeScript | ryOS, made with Cursor | W |
| [sindresorhus/ponyfill](https://github.com/sindresorhus/ponyfill) | 1,285 | — | 🦄 Like polyfill but with pony pureness | A |
| [webtorrent/bittorrent-dht](https://github.com/webtorrent/bittorrent-dht) | 1,281 | JavaScript | 🕸 Simple, robust, BitTorrent DHT implementation | A |
| [antirez/rax](https://github.com/antirez/rax) | 1,272 | C | A radix tree implementation in ANSI C | W |
| [simonw/showboat](https://github.com/simonw/showboat) | 1,256 | Go | Create executable documents that demonstrate an agent's work | W |
| [jshttp/mime-db](https://github.com/jshttp/mime-db) | 1,253 | JavaScript | Media Type Database | A |
| [davidbonnet/astring](https://github.com/davidbonnet/astring) | 1,248 | JavaScript | 🌳 Tiny and fast JavaScript code generator from an ESTree-compliant AST. |  |
| [cowboy/jquery-throttle-debounce](https://github.com/cowboy/jquery-throttle-debounce) | 1,111 | JavaScript | jQuery throttle / debounce: Sometimes, less is more! | A |
| [dotenvx/dotenv-expand](https://github.com/dotenvx/dotenv-expand) | 1,057 | JavaScript | Expand variables already on your machine for use in your .env file. | A |
| [nodejs/readable-stream](https://github.com/nodejs/readable-stream) | 1,049 | JavaScript | Node-core streams for userland | A |
| [niksy/throttle-debounce](https://github.com/niksy/throttle-debounce) | 1,044 | JavaScript | Throttle and debounce functions. | A |
| [guybedford/es-module-lexer](https://github.com/guybedford/es-module-lexer) | 1,037 | JavaScript | Low-overhead lexer dedicated to ES module parsing for fast analysis |  |
| [hughsk/envify](https://github.com/hughsk/envify) | 896 | JavaScript | :wrench: Selectively replace Node-style environment variables with plain strings. | A |
| [open-cli-tools/chokidar-cli](https://github.com/open-cli-tools/chokidar-cli) | 874 | JavaScript | Fast cross-platform cli utility to watch file system changes | A |
| [tc39/proposal-async-iteration](https://github.com/tc39/proposal-async-iteration) | 857 | HTML | Asynchronous iteration for JavaScript | A |
| [brehaut/color-js](https://github.com/brehaut/color-js) | 830 | JavaScript | A color management API for javascript | A |
| [evansm7/pico-mac](https://github.com/evansm7/pico-mac) | 820 | C | Run the popular umac emulator right on your Pi Pico! | W |
| [bnoordhuis/node-iconv](https://github.com/bnoordhuis/node-iconv) | 792 | JavaScript | node.js iconv bindings - text recoding for fun and profit! | A |
| [webpack/loader-utils](https://github.com/webpack/loader-utils) | 768 | JavaScript | utils for webpack loaders |  |
| [simonw/rodney](https://github.com/simonw/rodney) | 765 | Go | CLI tool for interacting with the web | W |
| [vitejs/launch-editor](https://github.com/vitejs/launch-editor) | 724 | JavaScript | Open file in editor from Node.js. |  |
| [nodejs/TSC](https://github.com/nodejs/TSC) | 693 | JavaScript | The Node.js Technical Steering Committee | A |
| [duanebester/gooey](https://github.com/duanebester/gooey) | 692 | Zig | Gooey is a hybrid immediate/retained mode UI framework designed for building fast, GPU-rendered applications o… | W |
| [ant-design/ant-design-colors](https://github.com/ant-design/ant-design-colors) | 689 | TypeScript | :art: Color Palettes Calculator of Ant Design | A |
| [max-mapper/websocket-stream](https://github.com/max-mapper/websocket-stream) | 667 | JavaScript | websockets with the node stream API | A |
| [follow-redirects/follow-redirects](https://github.com/follow-redirects/follow-redirects) | 587 | JavaScript | Node.js module that automatically follows HTTP(S) redirects | A |
| [fsevents/fsevents](https://github.com/fsevents/fsevents) | 568 | C | Native access to MacOS FSEvents in Node.js | A |
| [lydell/js-tokens](https://github.com/lydell/js-tokens) | 558 | JavaScript | Tiny JavaScript tokenizer. | A |
| [open-telemetry/semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai) | 546 | Python |  | W |
| [garycourt/murmurhash-js](https://github.com/garycourt/murmurhash-js) | 534 | JavaScript | An optimized JavaScript implementation of the MurmurHash algorithms. | A |
| [yargs/yargs-parser](https://github.com/yargs/yargs-parser) | 520 | JavaScript | :muscle: the mighty option parser used by yargs |  |
| [antirez/freakwan](https://github.com/antirez/freakwan) | 504 | Python | A floor-routing WAN implementing a chat over bare-LoRa (no LoRaWAN). | W |
| [verbose/verb](https://github.com/verbose/verb) | 481 | JavaScript | HEADS UP! Verb is going though a major transition, we've completely refactored everything from the ground up. … | A |
| [visionmedia/bytes.js](https://github.com/visionmedia/bytes.js) | 474 | JavaScript | node byte string parser | A |
| [antirez/disque-module](https://github.com/antirez/disque-module) | 471 | C | Disque ported as Redis module | W |
| [rollup/rollup-starter-app](https://github.com/rollup/rollup-starter-app) | 445 | JavaScript | Bare-bones example of how to create an application using Rollup | A |
| [nodejs/node-eps](https://github.com/nodejs/node-eps) | 440 | — | Node.js Enhancement Proposals for discussion on future API additions/changes to Node core | A |
| [simonw/simonwillisonblog](https://github.com/simonw/simonwillisonblog) | 433 | Python | The source code behind my blog | W |
| [Rich-Harris/estree-walker](https://github.com/Rich-Harris/estree-walker) | 425 | JavaScript | Traverse an ESTree-compliant AST | A |
| [paulmillr/readdirp](https://github.com/paulmillr/readdirp) | 422 | JavaScript | Recursive version of fs.readdir with small RAM & CPU footprint. | A |
| [lilianweng/multi-armed-bandit](https://github.com/lilianweng/multi-armed-bandit) | 421 | Python | Play with the solutions to the multi-armed-bandit problem. | W |
| [yiminghe/dom-align](https://github.com/yiminghe/dom-align) | 413 | JavaScript | Align DOM Node Flexibly | A |
| [tj/haml.js](https://github.com/tj/haml.js) | 409 | JavaScript | Faster Haml JavaScript implementation for nodejs | A |
| [aligrudi/neatvi](https://github.com/aligrudi/neatvi) | 404 | C | A vi/ex editor for editing UTF-8 text | W |
| [jshttp/on-finished](https://github.com/jshttp/on-finished) | 403 | JavaScript | Execute a callback when a request closes, finishes, or errors | A |
| [micromatch/anymatch](https://github.com/micromatch/anymatch) | 402 | JavaScript | :bangbang: Matches strings against configurable strings, globs, regular expressions, and/or functions | A |
| [fb55/entities](https://github.com/fb55/entities) | 391 | TypeScript | encode & decode HTML & XML entities with ease & speed |  |
| [jshttp/negotiator](https://github.com/jshttp/negotiator) | 386 | JavaScript | An HTTP content negotiator for Node.js | A |
| [tc39/proposal-cancelable-promises](https://github.com/tc39/proposal-cancelable-promises) | 376 | Shell | Former home of the now-withdrawn cancelable promises proposal for JavaScript | A |
| [jonschlinkert/kind-of](https://github.com/jonschlinkert/kind-of) | 357 | JavaScript | Get the native JavaScript type of a value, fast. Used by superstruct, micromatch and many others! | A |
| [npm/node-which](https://github.com/npm/node-which) | 354 | JavaScript | Like which(1) unix command. Find the first instance of an executable in the PATH. |  |
| [ChrisWren/grunt-nodemon](https://github.com/ChrisWren/grunt-nodemon) | 343 | JavaScript | Grunt task to run nodemon | A |
| [viggy28/streambed](https://github.com/viggy28/streambed) | 310 | Go | Stream Postgres to Apache Iceberg on S3 via logical replication, queryable over the Postgres wire protocol. | W |
| [darkskyapp/string-hash](https://github.com/darkskyapp/string-hash) | 307 | JavaScript | Fast string hashing function for Node.JS. |  |
| [Richienb/node-polyfill-webpack-plugin](https://github.com/Richienb/node-polyfill-webpack-plugin) | 301 | JavaScript | Polyfill Node.js core modules in Webpack. | A |
| [jshttp/statuses](https://github.com/jshttp/statuses) | 282 | JavaScript | HTTP status utility | A |
| [tlrobinson/long-stack-traces](https://github.com/tlrobinson/long-stack-traces) | 275 | JavaScript | Long stacktraces for V8 implemented in user-land JavaScript. [UNMAINTAINED] Use https://github.com/mattinsler/… | A |
| [jshttp/accepts](https://github.com/jshttp/accepts) | 266 | JavaScript | Higher-level content negotiation | A |
| [micromatch/braces](https://github.com/micromatch/braces) | 266 | JavaScript | Faster brace expansion for node.js. Besides being faster, braces is not subject to DoS attacks like minimatch,… | A |
| [winstonjs/logform](https://github.com/winstonjs/logform) | 266 | JavaScript | An mutable object format designed for chaining & objectMode streams | A |
| [isaacs/minipass](https://github.com/isaacs/minipass) | 263 | TypeScript | A stream implementation that does more by doing less | A |
| [kyx0r/nextvi](https://github.com/kyx0r/nextvi) | 259 | C | A small vi/ex terminal text editor (neatvi rewrite) | W |
| [antirez/redis-rb-cluster](https://github.com/antirez/redis-rb-cluster) | 251 | Ruby | Redis Cluster Ruby client based on redis-rb | W |
| [jshttp/content-disposition](https://github.com/jshttp/content-disposition) | 249 | TypeScript | Create and parse HTTP Content-Disposition header | A |
| [juliangruber/brace-expansion](https://github.com/juliangruber/brace-expansion) | 247 | JavaScript | Brace expansion, as known from sh/bash, in JavaScript | A |
| [pillarjs/finalhandler](https://github.com/pillarjs/finalhandler) | 247 | JavaScript | Node.js final http responder | A |
| [sindresorhus/deep-assign](https://github.com/sindresorhus/deep-assign) | 246 | JavaScript | [DEPRECATED] Recursive Object.assign() | A |
| [actions/python-versions](https://github.com/actions/python-versions) | 242 | PowerShell | Python builds for Actions Runner Images | W |
| [jshttp/type-is](https://github.com/jshttp/type-is) | 232 | TypeScript | Infer the content-type of a request. | A |
| [antirez/RESP3](https://github.com/antirez/RESP3) | 229 | — | RESP protocol V3 repository. Contains the specification, and other related resource | W |
| [Charca/astro-records](https://github.com/Charca/astro-records) | 217 | TypeScript | Astro SPA Demo | A |
| [antirez/redlock-rb](https://github.com/antirez/redlock-rb) | 213 | Ruby | Redlock Redis-based distributed locks implementation in Ruby | W |
| [eze-is/ai-partner-chat](https://github.com/eze-is/ai-partner-chat) | 213 | Python |  | W |
| [tapjs/signal-exit](https://github.com/tapjs/signal-exit) | 202 | TypeScript | when you want to fire an event no matter how a process exits. |  |
| [knpwrs/ms.macro](https://github.com/knpwrs/ms.macro) | 201 | JavaScript | Convert various time formats to milliseconds at build time in Babel. | A |
| [antonk52/lilconfig](https://github.com/antonk52/lilconfig) | 191 | JavaScript | Zero-dependency nodejs config seeker. | A |
| [mcollina/reusify](https://github.com/mcollina/reusify) | 185 | JavaScript | Reuse objects and functions with style |  |
| [verbose/verb-generate-readme](https://github.com/verbose/verb-generate-readme) | 172 | JavaScript | Generate your project's readme with verb. Requires verb v0.9.0 or higher. | A |
| [thlorenz/convert-source-map](https://github.com/thlorenz/convert-source-map) | 171 | JavaScript | Converts a source-map from/to  different formats. | A |
| [jonschlinkert/is-plain-object](https://github.com/jonschlinkert/is-plain-object) | 158 | JavaScript | Returns true if the given value is an object created by the Object constructor. | A |
| [lukeed/escalade](https://github.com/lukeed/escalade) | 155 | JavaScript | A tiny (183B to 210B) and fast utility to ascend parent directories | A |
| [lukeed/totalist](https://github.com/lukeed/totalist) | 151 | JavaScript | A tiny (195B to 224B) utility to recursively list all (total) files in a directory | A |
| [jshttp/content-type](https://github.com/jshttp/content-type) | 148 | TypeScript | Create and parse HTTP Content-Type header | A |
| [felixge/node-combined-stream](https://github.com/felixge/node-combined-stream) | 145 | JavaScript | A stream that emits multiple other streams one after another. | A |
| [Raynos/function-bind](https://github.com/Raynos/function-bind) | 140 | JavaScript |  | A |
| [ampproject/remapping](https://github.com/ampproject/remapping) | 138 | TypeScript | Remap sequential sourcemaps through transformations to point at the original source code |  |
| [redis/redis-rcp](https://github.com/redis/redis-rcp) | 136 | — | Redis Change Proposals | W |
| [juliangruber/balanced-match](https://github.com/juliangruber/balanced-match) | 134 | TypeScript | Match balanced character pairs, like { and } |  |
| [oven-sh/WebKit](https://github.com/oven-sh/WebKit) | 120 | JavaScript | WebKit with patches | W |
| [Gemini2350/ptp-wallclock](https://github.com/Gemini2350/ptp-wallclock) | 113 | C++ | This is a simple Wallclock for Raspberry Pi with a LED Display | W |
| [jridgewell/trace-mapping](https://github.com/jridgewell/trace-mapping) | 111 | TypeScript | Trace the original position through a source map |  |
| [jonschlinkert/isobject](https://github.com/jonschlinkert/isobject) | 108 | JavaScript | Is the value an object, and not an array or null? | A |
| [redis/redis-hashes](https://github.com/redis/redis-hashes) | 105 | — | Redis tarball SHA1 hashes | W |
| [DABH/colors.js](https://github.com/DABH/colors.js) | 105 | JavaScript | get colors in your node.js console | A |
| [simonw/present](https://github.com/simonw/present) | 102 | Swift | SwiftUI presentation software, every slide is a URL | W·W |
| [MichalStrehovsky/chibil](https://github.com/MichalStrehovsky/chibil) | 101 | C# | C compiler for .NET | W |
| [spdy-http2/spdy-transport](https://github.com/spdy-http2/spdy-transport) | 101 | JavaScript | SPDY v2, v3, v3.1 and HTTP2 transport implementation for node.js | A |
| [micromatch/nanomatch](https://github.com/micromatch/nanomatch) | 97 | JavaScript | Fast, minimal glob matcher for node.js. Similar to micromatch, minimatch and multimatch, but without support f… | A |
| [icitry/FPS.cob](https://github.com/icitry/FPS.cob) | 96 | COBOL |  | W |
| [micromatch/is-glob](https://github.com/micromatch/is-glob) | 96 | JavaScript | If you use globs, this will make your code faster. Returns `true` if the given string looks like a glob patter… | A |
| [antirez/gopher2redis](https://github.com/antirez/gopher2redis) | 94 | Ruby | A Ruby script that translates a directory structure and its files into the Redis keys to be served via Redis G… | W |
| [lukeed/premove](https://github.com/lukeed/premove) | 89 | JavaScript | A tiny (201B to 247B) utility to remove items recursively | A |
| [antfu/strip-literal](https://github.com/antfu/strip-literal) | 87 | TypeScript | Strip comments and string literals from JavaScript code |  |
| [yjucho1/articles](https://github.com/yjucho1/articles) | 85 | Jupyter Notebook | Papers I read | W |
| [gulpjs/glob-parent](https://github.com/gulpjs/glob-parent) | 83 | JavaScript | Extract the non-magic parent path from a glob string. | A |
| [antirez/ZOT](https://github.com/antirez/ZOT) | 82 | C | ZOT is a Z80, ZX Spectrum 48k and CP/M emulator | W |
| [nodelib/nodelib](https://github.com/nodelib/nodelib) | 80 | TypeScript | Monorepo for NodeLib libraries | A |
| [winstonjs/winston-transport](https://github.com/winstonjs/winston-transport) | 71 | JavaScript | Base stream implementations for winston@3 and up. | A |
| [dotenv-org/examples](https://github.com/dotenv-org/examples) | 69 | PHP | 🪜 Examples of using dotenv with various frameworks | A |
| [jaredhanson/utils-merge](https://github.com/jaredhanson/utils-merge) | 69 | JavaScript | merge() utility function |  |
| [Rich-Harris/sourcemap-codec](https://github.com/Rich-Harris/sourcemap-codec) | 69 | JavaScript | Encode/decode sourcemap mappings | A |
| [ljharb/shell-quote](https://github.com/ljharb/shell-quote) | 68 | JavaScript |  |  |
| [jonschlinkert/fill-range](https://github.com/jonschlinkert/fill-range) | 62 | JavaScript | Fill in a range of numbers or letters, positive or negative, optionally passing an increment or multiplier to … | A |
| [jshttp/forwarded](https://github.com/jshttp/forwarded) | 61 | JavaScript | Parse HTTP X-Forwarded-For header | A |
| [jridgewell/sourcemaps](https://github.com/jridgewell/sourcemaps) | 60 | TypeScript | Monorepo for various sourcemap libraries | A |
| [confh/Tiny](https://github.com/confh/Tiny) | 59 | Go | A lightweight programming language built with Go. | W |
| [lukeed/mk-dirs](https://github.com/lukeed/mk-dirs) | 56 | JavaScript | A tiny (381B to 419B) utility to make a directory and its parents, recursively | A |
| [jonathanong/ee-first](https://github.com/jonathanong/ee-first) | 54 | JavaScript | return the first event in a set of ee/event pairs | A |
| [json5/json5-spec](https://github.com/json5/json5-spec) | 54 | HTML | The JSON5 Data Interchange Format | A |
| [isaacs/isexe](https://github.com/isaacs/isexe) | 53 | TypeScript | Minimal module to check if a file is executable. |  |
| [stream-utils/destroy](https://github.com/stream-utils/destroy) | 53 | JavaScript | destroy a stream if possible | A |
| [sindresorhus/is-binary-path](https://github.com/sindresorhus/is-binary-path) | 50 | JavaScript | Check if a file path is a binary file | A |
| [isaacs/path-scurry](https://github.com/isaacs/path-scurry) | 47 | TypeScript |  | A |
| [dotenv-org/cli](https://github.com/dotenv-org/cli) | 46 | TypeScript |  | A |
| [voronind/range-regex](https://github.com/voronind/range-regex) | 45 | Python | Python integer range regexp generator module | A |
| [jonschlinkert/unixify](https://github.com/jonschlinkert/unixify) | 44 | JavaScript | Convert a windows file path to a unix-style file path. | A |
| [yiminghe/add-dom-event-listener](https://github.com/yiminghe/add-dom-event-listener) | 40 | JavaScript | add dom event listener. normalize ie and others | A |
| [partme-ai/teams-of-agents](https://github.com/partme-ai/teams-of-agents) | 37 | Shell | 我的 OpenClaw 智能体团队 | A·W |
| [jonschlinkert/is-primitive](https://github.com/jonschlinkert/is-primitive) | 37 | JavaScript | Is the typeof value a javascript primitive? | A |
| [xpepermint/query-types](https://github.com/xpepermint/query-types) | 37 | JavaScript | Handles numeric and boolean values for Express req.query object. | A |
| [antirez/partitions](https://github.com/antirez/partitions) | 36 | Tcl | Partitions.tcl is a Tcl program to simulate partitions between physical hosts | W |
| [ljharb/get-intrinsic](https://github.com/ljharb/get-intrinsic) | 36 | JavaScript | Get and robustly cache all JS language-level intrinsics at first require time. | A |
| [simonw/commit-rewriter](https://github.com/simonw/commit-rewriter) | 34 | Python | Python web app to help rewrite your commit messages | W |
| [jridgewell/sourcemap-codec](https://github.com/jridgewell/sourcemap-codec) | 33 | TypeScript | Encode/decode sourcemap mappings |  |
| [micromatch/extglob](https://github.com/micromatch/extglob) | 32 | JavaScript | Extended globs. Add (almost) the expressive power of regular expressions to glob patterns. | A |
| [danielgindi/node-autodetect-decoder-stream](https://github.com/danielgindi/node-autodetect-decoder-stream) | 31 | JavaScript | An iconv-lite stream that autodetects the encoding and fallbacks to a specified fallback encoding. | A |
| [jonschlinkert/parse-filepath](https://github.com/jonschlinkert/parse-filepath) | 30 | JavaScript | Parse a filepath and return an object of path parts. Falls back on native node.js `path.parse` if it exists | A |
| [ChALkeR/safer-buffer](https://github.com/ChALkeR/safer-buffer) | 28 | JavaScript | Modern Buffer API polyfill without footguns | A |
| [micromatch/expand-brackets](https://github.com/micromatch/expand-brackets) | 27 | JavaScript | Expand POSIX bracket expressions (character classes) in glob patterns. | A |
| [numi-hq/open-design](https://github.com/numi-hq/open-design) | 27 | — | Design Contributions for Open Source Software | A |
| [Rich-Harris/is-reference](https://github.com/Rich-Harris/is-reference) | 26 | JavaScript | Determine whether an AST node is a reference |  |
| [winstonjs/triple-beam](https://github.com/winstonjs/triple-beam) | 26 | JavaScript | Definitions of levels for logging purposes & shareable Symbol constants. | A |
| [isaacs/npm](https://github.com/isaacs/npm) | 25 | Shell | GitHub Action for interacting with npm | A |
| [micromatch/is-extglob](https://github.com/micromatch/is-extglob) | 24 | JavaScript | Returns true if a string has an extglob | A |
| [micromatch/is-valid-glob](https://github.com/micromatch/is-valid-glob) | 24 | JavaScript | Return true if a value is a valid glob pattern string,  or array of glob patterns. | A |
| [es-shims/get-own-property-symbols](https://github.com/es-shims/get-own-property-symbols) | 23 | JavaScript | ES6 Object.getOwnPropertySymbols partial polyfill | A |
| [ant-design/fast-color](https://github.com/ant-design/fast-color) | 23 | TypeScript |  | A |
| [jridgewell/gen-mapping](https://github.com/jridgewell/gen-mapping) | 23 | TypeScript |  | A |
| [kissyteam/menu](https://github.com/kissyteam/menu) | 23 | JavaScript | ui menu | A |
| [jonschlinkert/is-absolute](https://github.com/jonschlinkert/is-absolute) | 22 | JavaScript | Returns true if a filepath is absolute. The original path-is-absolute. | A |
| [sindresorhus/is-text-path](https://github.com/sindresorhus/is-text-path) | 21 | JavaScript | Check if a file path is a text file | A |
| [jamestalmage/is-file-stream](https://github.com/jamestalmage/is-file-stream) | 19 | JavaScript | Detect if a stream is a file stream | A |
| [jonschlinkert/repeat-element](https://github.com/jonschlinkert/repeat-element) | 19 | JavaScript | Create an array by repeating the given string n times. | A |
| [chalk/supports-color-cli](https://github.com/chalk/supports-color-cli) | 18 | JavaScript | Detect whether a terminal supports color | A |
| [inspect-js/has-symbols](https://github.com/inspect-js/has-symbols) | 18 | JavaScript | Determine if the JS environment has Symbol support. Supports spec, or shams. | A |
| [inhai-wiki/feishu-whiteboard-themes](https://github.com/inhai-wiki/feishu-whiteboard-themes) | 17 | — | 飞书画板主题库：为 Claude Code + lark-cli 画板创作提供 32 种可复用视觉风格模板 | W |
| [jonschlinkert/contains-path](https://github.com/jonschlinkert/contains-path) | 17 | JavaScript | Return true if a file path contains the given path. | A |
| [sudodoki/toggle-selection](https://github.com/sudodoki/toggle-selection) | 17 | JavaScript | Remove user selection and then get it back on | A |
| [alexbrazier/simple-update-notifier](https://github.com/alexbrazier/simple-update-notifier) | 16 | TypeScript | Simple update notifier to check for npm updates for cli applications | A |
| [pothos/bpf-cgroup-filter](https://github.com/pothos/bpf-cgroup-filter) | 15 | C | Examples for cgroup socket ingress/egress BPF filters with systemd | W |
| [jonschlinkert/is-relative](https://github.com/jonschlinkert/is-relative) | 14 | JavaScript | Returns `true` if a file path appears to be relative. Moved from the "relative" lib. | A |
| [simonw/condense-json](https://github.com/simonw/condense-json) | 14 | Python | Python function for condensing JSON using replacement strings | W |
| [TrySound/read-cache](https://github.com/TrySound/read-cache) | 11 | JavaScript | Reads and caches the entire contents of a file until it is modified |  |
| [jridgewell/resolve-uri](https://github.com/jridgewell/resolve-uri) | 11 | JavaScript | Resolve a URI relative to an optional base URI | A |
| [ljharb/es-errors](https://github.com/ljharb/es-errors) | 11 | JavaScript | A simple cache for a few of the JS Error constructors. | A |
| [unshiftio/requires-port](https://github.com/unshiftio/requires-port) | 11 | JavaScript | Check if a protocol requires a certain port number to be added to an URL. | A |
| [sapphi-red/artichokie](https://github.com/sapphi-red/artichokie) | 10 | TypeScript | Mutual callable worker thread pool with fallback. Based on okie. |  |
| [simonw/pwasm](https://github.com/simonw/pwasm) | 10 | WebAssembly | A WebAssembly engine in pure Python | W |
| [micromatch/has-glob](https://github.com/micromatch/has-glob) | 9 | JavaScript | Returns `true` if an array has a glob pattern. | A |
| [beryllw/openclaw-fluss-hook](https://github.com/beryllw/openclaw-fluss-hook) | 8 | TypeScript |  | W |
| [micromatch/expand-braces](https://github.com/micromatch/expand-braces) | 8 | JavaScript | Wrapper for [braces] to enable brace expansion for arrays of patterns. | A |
| [jonschlinkert/path-ends-with](https://github.com/jonschlinkert/path-ends-with) | 8 | JavaScript | Return `true` if a file path ends with the given string. | A |
| [ljharb/call-bind-apply-helpers](https://github.com/ljharb/call-bind-apply-helpers) | 7 | JavaScript | Helper functions around Function call/apply/bind, for use in `call-bind` | A |
| [crissdev/is-keyword-js](https://github.com/crissdev/is-keyword-js) | 6 | JavaScript | A simple way to check if a string is a keyword or reserved keyword in JavaScript | A |
| [ljharb/call-bound](https://github.com/ljharb/call-bound) | 6 | JavaScript | Robust call-bound JavaScript intrinsics, using `call-bind` and `get-intrinsic`. | A |
| [es-shims/es-object-atoms](https://github.com/es-shims/es-object-atoms) | 6 | JavaScript | ES Object-related atoms: Object, ToObject, RequireObjectCoercible | A |
| [beryllw/dingtalk-flink-connector](https://github.com/beryllw/dingtalk-flink-connector) | 5 | Java |  | W |
| [inspect-js/has-tostringtag](https://github.com/inspect-js/has-tostringtag) | 5 | JavaScript | Determine if the JS environment has `Symbol.toStringTag` support. Supports spec, or shams. | A |
| [joyeecheung/node-dep-codemod](https://github.com/joyeecheung/node-dep-codemod) | 5 | JavaScript | A collection of JSCodeshift codemod scripts for migrating code that uses deprecated Node.js APIs | A |
| [ljharb/es-define-property](https://github.com/ljharb/es-define-property) | 5 | JavaScript | `Object.defineProperty`, but not IE 8's broken one. | A |
| [Mercury7353/EvoChamber](https://github.com/Mercury7353/EvoChamber) | 4 | Python |  | A·W |
| [alvinunreal/openpets](https://github.com/alvinunreal/openpets) | 4 | — | Compatibility release mirror for migrated OpenPets installs. Canonical source and releases: https://github.com… | A·W |
| [hyphanet/Thingamablog-Freenet](https://github.com/hyphanet/Thingamablog-Freenet) | 4 | Java | Freenet port of Thingamablog (has been reviewed and bundled in the past but not any more) | W |
| [3rd-Eden/colorspace](https://github.com/3rd-Eden/colorspace) | 4 | JavaScript | Generate HEX colors for a given namespace. | A |
| [es-shims/math-intrinsics](https://github.com/es-shims/math-intrinsics) | 4 | JavaScript | ES Math-related intrinsics and helpers, robustly cached. | A |
| [jridgewell/set-array](https://github.com/jridgewell/set-array) | 4 | TypeScript |  | A |
| [ljharb/.github](https://github.com/ljharb/.github) | 4 | — |  | A |
| [ljharb/get-proto](https://github.com/ljharb/get-proto) | 4 | JavaScript | Robustly get the [[Prototype]] of an object. Uses the best available method. | A |
| [beryllw/fluss-gateway](https://github.com/beryllw/fluss-gateway) | 3 | Rust |  | W |
| [es-shims/es-set-tostringtag](https://github.com/es-shims/es-set-tostringtag) | 3 | JavaScript | A helper to optimistically set Symbol.toStringTag, when possible. | A |
| [inspect-js/hasOwn](https://github.com/inspect-js/hasOwn) | 3 | JavaScript | A robust, ES3 compatible, "has own property" predicate. | A |
| [ljharb/gopd](https://github.com/ljharb/gopd) | 3 | JavaScript | `Object.getOwnPropertyDescriptor`, but accounts for IE's broken implementation. | A |
| [es-shims/dunder-proto](https://github.com/es-shims/dunder-proto) | 2 | JavaScript | If available, the `Object.prototype.__proto__` accessor and mutator, call-bound. | A |
| [deerflow/deerflow](https://github.com/deerflow/deerflow) | 1 | — | About me | A·W |
| [sumantapani-pm/sumantapani23.github.io](https://github.com/sumantapani-pm/sumantapani23.github.io) | 1 | HTML | "AI Product Manager Portfolio \| Generative AI & Fintech Operations Strategy." | A·W |
| [NeakHuang/OpenSpec-OMC-Integration-Team](https://github.com/NeakHuang/OpenSpec-OMC-Integration-Team) | 1 | Shell |  | W |
| [chintanonweb/lazarus](https://github.com/chintanonweb/lazarus) | 1 | TypeScript |  | W |
| [wenbo0527/fintech-data-portal](https://github.com/wenbo0527/fintech-data-portal) | 1 | Vue | 数据产品经理作品集 - 企业级数据门户Demo | A |
| [wenbo0527/python-MAB](https://github.com/wenbo0527/python-MAB) | 1 | Python | [归档] GitHub 官方 everydeveloper 模板 fork，已用 ab-experiment-split 替代 | A |
| [ljharb/function-bind](https://github.com/ljharb/function-bind) | 0 | JavaScript |  | A |
| [wenbo0527/ask-xiaoshu](https://github.com/wenbo0527/ask-xiaoshu) | 0 | TypeScript | 🔍 金融 Data Agent · 自然语言问数 · 100+ 指标体系 · 业务解读生成 · 已上线迭代中 | A |
| [wenbo0527/document-repository](https://github.com/wenbo0527/document-repository) | 0 | — | 产品管理文档仓库 - Tony Stark 管理 | A |
| [wenbo0527/weight-loss-wechat](https://github.com/wenbo0527/weight-loss-wechat) | 0 | Vue | [归档] 微信小程序·减重管理实验项目（2026-06 后未维护） | A |
| [wenbo0527/writings](https://github.com/wenbo0527/writings) | 0 | — | 文博的文章集 - AI时代产品经理的思考与实践 | A |

### 🌐 Web / 前端 / UI（185 个）

| 仓库 | ⭐ | 语言 | 简介 | 出现于 |
|:---|---:|:---|:---|:---|
| [donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer) | 378,111 | Python | Learn how to design large-scale systems. Prep for the system design interview.  Includes Anki flashcards. | W |
| [nilbuild/developer-roadmap](https://github.com/nilbuild/developer-roadmap) | 372,175 | TypeScript | Interactive roadmaps, guides and other educational content to help developers grow in their careers. | W |
| [react/react](https://github.com/react/react) | 252,708 | JavaScript | The library for web and native user interfaces. | A·W |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 202,376 | TypeScript | Supercharge your AI agents with data from the web and beyond. Building the library for superintelligence. 🔥 | W |
| [microsoft/vscode](https://github.com/microsoft/vscode) | 195,508 | TypeScript | Visual Studio Code | A |
| [avelino/awesome-go](https://github.com/avelino/awesome-go) | 194,297 | Go | A curated list of awesome Go frameworks, libraries and software | W |
| [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) | 168,830 | Shell | A complete AI agency at your fingertips - From frontend wizards to Reddit community ninjas, from whimsy inject… | W |
| [langflow-ai/langflow](https://github.com/langflow-ai/langflow) | 156,715 | Python | Langflow is a powerful tool for building and deploying AI-powered agents and workflows. | W |
| [vercel/next.js](https://github.com/vercel/next.js) | 143,648 | JavaScript | The React Framework | A |
| [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | 128,349 | TypeScript | Composable, accessible components with thoughtful defaults. Build your own component library with code you can… | W |
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | 127,826 | — | A collection of DESIGN.md files analysis by popular brand design systems. Drop one into your project and let c… | W |
| [react/react-native](https://github.com/react/react-native) | 126,941 | C++ | A framework for building native applications using React | A·W |
| [axios/axios](https://github.com/axios/axios) | 109,366 | JavaScript | Promise based HTTP client for the browser and node.js | A·W |
| [react/create-react-app](https://github.com/react/create-react-app) | 103,230 | JavaScript | Set up a modern web app by running one command. | W |
| [microsoft/playwright](https://github.com/microsoft/playwright) | 100,354 | TypeScript | Playwright is a framework for Web Testing and Automation. It allows testing Chromium, Firefox and WebKit with … | A·W |
| [ant-design/ant-design](https://github.com/ant-design/ant-design) | 100,242 | TypeScript | An enterprise-class UI design language and React UI library | A |
| [microsoft/Web-Dev-For-Beginners](https://github.com/microsoft/Web-Dev-For-Beginners) | 97,120 | JavaScript | 24 Lessons, 12 Weeks, Get Started as a Web Developer | W |
| [Developer-Y/cs-video-courses](https://github.com/Developer-Y/cs-video-courses) | 84,869 | — | List of Computer Science courses with video lectures. | W |
| [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist) | 74,755 | MDX | 🗂 The essential checklist for modern web development, for humans and AI agents | W |
| [fffaraz/awesome-cpp](https://github.com/fffaraz/awesome-cpp) | 74,465 | — | A curated list of awesome C++ (or C) frameworks, libraries, resources, and shiny things. Inspired by awesome-.… | W |
| [vuejs/awesome-vue](https://github.com/vuejs/awesome-vue) | 73,472 | — | 🎉 A curated list of awesome things related to Vue.js | W |
| [lodash/lodash](https://github.com/lodash/lodash) | 61,325 | JavaScript | A modern JavaScript utility library delivering modularity, performance, & extras. | A |
| [remix-run/react-router](https://github.com/remix-run/react-router) | 56,637 | TypeScript | Declarative routing for React | A |
| [vsouza/awesome-ios](https://github.com/vsouza/awesome-ios) | 54,012 | Swift | A curated list of awesome iOS ecosystem, including Objective-C and Swift Projects | W |
| [dkhamsing/open-source-ios-apps](https://github.com/dkhamsing/open-source-ios-apps) | 53,310 | — | :iphone: Collaborative List of Open-Source iOS Apps | W |
| [tldraw/tldraw](https://github.com/tldraw/tldraw) | 51,440 | TypeScript | Build infinite canvas apps in React with the tldraw SDK. World's best, top-most agent recommended #1 five star… | W |
| [iamkun/dayjs](https://github.com/iamkun/dayjs) | 48,647 | JavaScript | ⏰ Day.js 2kB immutable date-time library alternative to Moment.js with the same modern API | A |
| [GitHubDaily/GitHubDaily](https://github.com/GitHubDaily/GitHubDaily) | 48,478 | — | 坚持分享 GitHub 上高质量、有趣实用的开源技术教程、开发者工具、编程网站、技术资讯。A list cool, interesting projects of GitHub. | W |
| [Asabeneh/30-Days-Of-JavaScript](https://github.com/Asabeneh/30-Days-Of-JavaScript) | 47,006 | JavaScript | 30 days of JavaScript programming challenge is a step-by-step guide to learn JavaScript programming language i… | W |
| [curl/curl](https://github.com/curl/curl) | 43,536 | C | A command line tool and library for transferring data with URL syntax, supporting DICT, FILE, FTP, FTPS, GOPHE… | A |
| [goabstract/Awesome-Design-Tools](https://github.com/goabstract/Awesome-Design-Tools) | 41,924 | JavaScript | The best design tools and plugins for everything 👉 | W |
| [styled-components/styled-components](https://github.com/styled-components/styled-components) | 41,046 | TypeScript | Fast, expressive styling for React. Server components, client components, streaming SSR, React Native—one API. | A |
| [evanw/esbuild](https://github.com/evanw/esbuild) | 40,136 | Go | An extremely fast bundler for the web | A |
| [remix-run/remix](https://github.com/remix-run/remix) | 33,458 | TypeScript | The fully-stacked web framework | A |
| [postcss/postcss](https://github.com/postcss/postcss) | 28,968 | TypeScript | Transforming styles with JS plugins | A |
| [caolan/async](https://github.com/caolan/async) | 28,119 | JavaScript | Async utilities for node and the browser | A |
| [zloirock/core-js](https://github.com/zloirock/core-js) | 25,516 | JavaScript | Standard Library | A |
| [chromium/chromium](https://github.com/chromium/chromium) | 25,366 | — | The official GitHub mirror of the Chromium source | A |
| [postcss/autoprefixer](https://github.com/postcss/autoprefixer) | 22,196 | JavaScript | Parse CSS and add vendor prefixes to rules by Can I Use | A |
| [rrweb-io/rrweb](https://github.com/rrweb-io/rrweb) | 20,381 | TypeScript | record and replay the web | W |
| [radix-ui/primitives](https://github.com/radix-ui/primitives) | 19,510 | TypeScript | Radix Primitives is an open-source UI component library for building high-quality, accessible design systems a… | W |
| [karpathy/micrograd](https://github.com/karpathy/micrograd) | 18,967 | Jupyter Notebook | A tiny scalar-valued autograd engine and a neural net library on top of it with PyTorch-like API | W·W |
| [css-modules/css-modules](https://github.com/css-modules/css-modules) | 18,037 | — | Documentation about css-modules | A |
| [emotion-js/emotion](https://github.com/emotion-js/emotion) | 18,025 | JavaScript | 👩‍🎤 CSS-in-JS library designed for high performance style composition | A |
| [aniftyco/awesome-tailwindcss](https://github.com/aniftyco/awesome-tailwindcss) | 15,237 | — | 😎 Awesome things related to Tailwind CSS | W |
| [browserify/browserify](https://github.com/browserify/browserify) | 14,690 | JavaScript | browser-side require() the node.js way | A |
| [pandao/editor.md](https://github.com/pandao/editor.md) | 14,311 | JavaScript | The open source embeddable online markdown editor (component). | A·W |
| [browserslist/browserslist](https://github.com/browserslist/browserslist) | 13,588 | JavaScript | 🦔 Share target browsers between different front-end tools, like Autoprefixer, Stylelint and babel-preset-env | A |
| [paulmillr/chokidar](https://github.com/paulmillr/chokidar) | 12,269 | TypeScript | Minimal and efficient cross-platform file watching library | A |
| [stylelint/stylelint](https://github.com/stylelint/stylelint) | 11,551 | JavaScript | A mighty CSS linter that helps you avoid errors and enforce conventions. | A |
| [mixmark-io/turndown](https://github.com/mixmark-io/turndown) | 11,511 | JavaScript | 🛏 An HTML to Markdown converter written in JavaScript | A·W |
| [debug-js/debug](https://github.com/debug-js/debug) | 11,458 | JavaScript | A tiny JavaScript debugging utility modelled after Node.js core's debugging technique. Works in Node.js and we… | A |
| [webdriverio/webdriverio](https://github.com/webdriverio/webdriverio) | 9,883 | TypeScript | Next-gen browser and mobile automation test framework for Node.js | A |
| [open-slide/open-slide](https://github.com/open-slide/open-slide) | 9,789 | TypeScript | A slide framework built for agents. | A·W |
| [ljharb/qs](https://github.com/ljharb/qs) | 8,950 | JavaScript | A querystring parser and serializer with nesting support | A |
| [unovue/reka-ui](https://github.com/unovue/reka-ui) | 6,961 | TypeScript | An open-source UI component library for building high-quality, accessible design systems and web apps for Vue.… | W |
| [stubbornella/oocss](https://github.com/stubbornella/oocss) | 6,172 | JavaScript | Object Oriented CSS Framework | W |
| [alrra/browser-logos](https://github.com/alrra/browser-logos) | 6,044 | — | 🗂 High resolution web browser logos | A |
| [serialport/node-serialport](https://github.com/serialport/node-serialport) | 5,996 | TypeScript | Access serial ports with JavaScript. Linux, OSX and Windows. Welcome your robotic JavaScript overlords. Better… | A |
| [awesome-css-group/awesome-css](https://github.com/awesome-css-group/awesome-css) | 5,667 | — | :art: A curated contents of amazing CSS :) | W |
| [emacs-lsp/lsp-mode](https://github.com/emacs-lsp/lsp-mode) | 5,138 | Emacs Lisp | Emacs client/library for the Language Server Protocol | W |
| [w3c/csswg-drafts](https://github.com/w3c/csswg-drafts) | 4,909 | Bikeshed | CSS Working Group Editor Drafts | A |
| [meta/prop-types](https://github.com/meta/prop-types) | 4,443 | JavaScript | Runtime type checking for React props and similar objects | A |
| [kohler/gifsicle](https://github.com/kohler/gifsicle) | 4,354 | C | Create, manipulate, and optimize GIF images and animations | W |
| [zpao/qrcode.react](https://github.com/zpao/qrcode.react) | 4,296 | TypeScript | A <QRCode/> component for use with React. | A |
| [assemble/assemble](https://github.com/assemble/assemble) | 4,252 | CSS | Get the rocks out of your socks! Assemble makes you fast at web development! Used by thousands of projects for… | A |
| [umijs/dumi](https://github.com/umijs/dumi) | 3,796 | JavaScript | 📖 Static Site Generator for component library development | A |
| [primus/eventemitter3](https://github.com/primus/eventemitter3) | 3,533 | JavaScript | EventEmitter3 - Because there's also a number 2. And we're faster. |  |
| [tj/consolidate.js](https://github.com/tj/consolidate.js) | 3,457 | JavaScript | Template engine consolidation library for node.js | A |
| [amilajack/eslint-plugin-compat](https://github.com/amilajack/eslint-plugin-compat) | 3,188 | TypeScript | Check the browser compatibility of your code | A |
| [SeleniumHQ/selenium-ide](https://github.com/SeleniumHQ/selenium-ide) | 3,118 | TypeScript | Open Source record and playback test automation for the web. | A |
| [react-component/slider](https://github.com/react-component/slider) | 3,084 | TypeScript | 🎚️ Accessible React slider for single values, ranges, marks, and editable handles. | A |
| [micromatch/micromatch](https://github.com/micromatch/micromatch) | 3,046 | JavaScript | Highly optimized wildcard and glob matching library. Faster, drop-in replacement to minimatch and multimatch. … | A |
| [nkbt/react-copy-to-clipboard](https://github.com/nkbt/react-copy-to-clipboard) | 2,367 | JavaScript | Copy-to-clipboard React component | A |
| [Zxilly/go-size-analyzer](https://github.com/Zxilly/go-size-analyzer) | 2,199 | Go | A tool for analyzing the size of compiled Go binaries, offering cross-platform support, detailed breakdowns, a… | W |
| [frenic/csstype](https://github.com/frenic/csstype) | 1,818 | TypeScript | Strict TypeScript and Flow types for style based on MDN data | A |
| [thysultan/stylis](https://github.com/thysultan/stylis) | 1,768 | JavaScript | light – weight css preprocessor | A |
| [alexeyraspopov/picocolors](https://github.com/alexeyraspopov/picocolors) | 1,757 | JavaScript | The tiniest and the fastest library for terminal output formatting with ANSI colors | A |
| [jonschlinkert/markdown-toc](https://github.com/jonschlinkert/markdown-toc) | 1,757 | JavaScript | API and CLI for generating a markdown TOC (table of contents) for a README or any markdown files. Uses Remarka… | A |
| [anubhavsrivastava/awesome-ui-component-library](https://github.com/anubhavsrivastava/awesome-ui-component-library) | 1,731 | JavaScript | Curated list of framework component libraries for UI styles/toolkit | W |
| [madyankin/postcss-modules](https://github.com/madyankin/postcss-modules) | 1,624 | JavaScript | PostCSS plugin to use CSS Modules everywhere |  |
| [scroll-into-view/scroll-into-view-if-needed](https://github.com/scroll-into-view/scroll-into-view-if-needed) | 1,452 | TypeScript | Element.scrollIntoView ponyfills for things like "if-needed" and "smooth" | A |
| [postcss/postcss-import](https://github.com/postcss/postcss-import) | 1,409 | JavaScript | PostCSS plugin to inline at-import rules content |  |
| [react-component/table](https://github.com/react-component/table) | 1,374 | TypeScript | 📋 Low-level table primitives for React, maintained in the Ant Design ecosystem. | A |
| [microsoft/tslib](https://github.com/microsoft/tslib) | 1,348 | TypeScript | Runtime library for TypeScript helpers. |  |
| [react-component/tree](https://github.com/react-component/tree) | 1,274 | TypeScript | 🌳 Accessible tree view primitives for React, maintained in the Ant Design ecosystem. | A |
| [ant-design/ant-design-icons](https://github.com/ant-design/ant-design-icons) | 1,104 | TypeScript | ⭐ Ant Design SVG Icons | A |
| [csstools/postcss-plugins](https://github.com/csstools/postcss-plugins) | 1,061 | CSS | PostCSS Tools and Plugins | A |
| [react-component/field-form](https://github.com/react-component/field-form) | 1,028 | TypeScript | 📝 Performance-first React form state manager with field subscriptions, validation, lists, dependencies, and ho… | A |
| [overflowy/make-look-scanned](https://github.com/overflowy/make-look-scanned) | 1,000 | Go | Makes PDFs look scanned (CLI or in the browser via WASM) | W |
| [rollup/rollup-starter-lib](https://github.com/rollup/rollup-starter-lib) | 991 | JavaScript | Bare-bones example of how to create a library using Rollup | A |
| [web-platform-dx/web-features](https://github.com/web-platform-dx/web-features) | 962 | YAML | Exploring how to present Web platform features adoptability | A |
| [react-component/tooltip](https://github.com/react-component/tooltip) | 944 | TypeScript | 💡 Positioned React tooltip for hover, focus, click, and controlled popup flows. | A |
| [react-component/select](https://github.com/react-component/select) | 941 | TypeScript | 🎯 Composable Select component for React, with search, async-friendly option data, custom rendering, and virtua… | A |
| [yukiyokotani/office-open-xml-viewer](https://github.com/yukiyokotani/office-open-xml-viewer) | 878 | TypeScript | A browser-based viewer for Office Open XML documents that renders to an HTML Canvas element. | W |
| [browserslist/update-db](https://github.com/browserslist/update-db) | 862 | JavaScript | CLI tool to update caniuse-lite to refresh target browsers from Browserslist config | A |
| [csstools/postcss-normalize](https://github.com/csstools/postcss-normalize) | 833 | CSS | Use the parts of normalize.css (or sanitize.css) you need from your browserslist | A |
| [react-component/virtual-list](https://github.com/react-component/virtual-list) | 814 | TypeScript | 📜 Virtual scrolling list component for React. | A |
| [mdn/data](https://github.com/mdn/data) | 786 | JavaScript | This repository contains general data for Web technologies | A |
| [react-component/progress](https://github.com/react-component/progress) | 708 | TypeScript | 📊 Lightweight React line and circle progress indicators with SVG rendering. | A |
| [react-component/menu](https://github.com/react-component/menu) | 702 | TypeScript | 🧭 Accessible React menu primitives for navigation, command surfaces, and nested item trees. | A |
| [react-component/pagination](https://github.com/react-component/pagination) | 676 | TypeScript | 📄 React pagination primitives for page navigation, size changing, quick jumping, and locale-aware controls. | A |
| [react-component/animate](https://github.com/react-component/animate) | 675 | JavaScript | anim react element easily | A |
| [react-component/util](https://github.com/react-component/util) | 672 | TypeScript | 🛠️ Shared React utilities for rc-component packages. | A |
| [whitequark/ipaddr.js](https://github.com/whitequark/ipaddr.js) | 666 | JavaScript | IP address manipulation library in JavaScript | A |
| [chainbase-labs/Agentkey](https://github.com/chainbase-labs/Agentkey) | 656 | Shell | Connect your AI agent to the world — Web search, Social media, Crypto & On-chain data. One plugin, zero extra … | A·W |
| [feross/clipboard-copy](https://github.com/feross/clipboard-copy) | 632 | JavaScript | Lightweight copy to clipboard for the web | A |
| [Taskosaur/Taskosaur](https://github.com/Taskosaur/Taskosaur) | 623 | TypeScript | Open Source Project Management with Conversational AI Task Execution. Built for teams who want conversational … | A·W |
| [browserslist/caniuse-lite](https://github.com/browserslist/caniuse-lite) | 617 | JavaScript | A smaller version of caniuse-db, with only the essentials! | A |
| [react-component/tabs](https://github.com/react-component/tabs) | 574 | TypeScript | 📑 Flexible React tabs with overflow, editable items, custom tab bars, and accessible panels. | A |
| [mineral-ui/mineral-ui](https://github.com/mineral-ui/mineral-ui) | 556 | JavaScript | A design system and React component library for the web brought to you by CA Technologies. | A |
| [box/box-ui-elements](https://github.com/box/box-ui-elements) | 551 | JavaScript | React Components for Box's Design System and Pluggable Components | A |
| [react-component/color-picker](https://github.com/react-component/color-picker) | 456 | TypeScript | 🎨 A compact color picker panel for React. | A |
| [react-component/dialog](https://github.com/react-component/dialog) | 455 | TypeScript | 💬 A composable dialog component for React. | A |
| [tj/node-querystring](https://github.com/tj/node-querystring) | 455 | JavaScript | querystring parser for node and the browser - supporting nesting (used by Express, Connect, etc) | A |
| [RJWadley/stylelint-no-unsupported-browser-features](https://github.com/RJWadley/stylelint-no-unsupported-browser-features) | 454 | JavaScript | Disallow features that aren't supported by your target browser audience. | A |
| [react-component/drawer](https://github.com/react-component/drawer) | 425 | TypeScript | 🚪 Accessible React drawer component with portal rendering, masks, nested push behavior, keyboard close handlin… | A |
| [react-component/trigger](https://github.com/react-component/trigger) | 392 | TypeScript | 🎯 Popup trigger and alignment primitive for React. | A |
| [feross/run-parallel](https://github.com/feross/run-parallel) | 385 | JavaScript | Run an array of functions in parallel |  |
| [react-component/notification](https://github.com/react-component/notification) | 384 | TypeScript | 🔔 Hook-based React notification primitives for stacked, animated, and accessible notices. | A |
| [ArnaudBarre/eslint-plugin-react-refresh](https://github.com/ArnaudBarre/eslint-plugin-react-refresh) | 347 | TypeScript | Validate that your components can safely be updated with Fast Refresh | A |
| [react-component/collapse](https://github.com/react-component/collapse) | 333 | TypeScript | 🪗 A flexible collapse and accordion component for React. | A |
| [react-component/input-number](https://github.com/react-component/input-number) | 324 | TypeScript | 🔢 Accessible React number input with precision, formatting, keyboard, and wheel support. | A |
| [tmpfs-archive/async-validate](https://github.com/tmpfs-archive/async-validate) | 314 | JavaScript | Asynchronous type validation for node and the browser | A |
| [react-component/tree-select](https://github.com/react-component/tree-select) | 313 | TypeScript | 🌳 React TreeSelect component for choosing values from tree data, with search, checkable nodes, async loading, … | A |
| [react-component/picker](https://github.com/react-component/picker) | 306 | TypeScript | 📅 React date, time, range, and panel picker primitives with pluggable date-library generate configs. | A |
| [ant-design/cssinjs](https://github.com/ant-design/cssinjs) | 288 | TypeScript |  | A |
| [react-component/cascader](https://github.com/react-component/cascader) | 235 | TypeScript | 🧭 React Cascader component for selecting values from hierarchical option trees, with search, multiple selectio… | A |
| [scroll-into-view/smooth-scroll-into-view-if-needed](https://github.com/scroll-into-view/smooth-scroll-into-view-if-needed) | 221 | TypeScript | Smoothly scroll elements into view, cross browser! | A |
| [react-component/image](https://github.com/react-component/image) | 211 | TypeScript | 🖼️ Image display, fallback, and preview tooling for React. | A |
| [browserslist/browserslist-example](https://github.com/browserslist/browserslist-example) | 204 | CSS | What tools and how uses Browserslist | A |
| [react-component/resize-observer](https://github.com/react-component/resize-observer) | 201 | JavaScript | 📏 React ResizeObserver wrapper with render-prop and batch collection support. | A |
| [react-component/switch](https://github.com/react-component/switch) | 196 | JavaScript | 🔘 Accessible React switch for boolean state with controlled and uncontrolled modes. | A |
| [feross/queue-microtask](https://github.com/feross/queue-microtask) | 190 | JavaScript | fast, tiny `queueMicrotask` shim for modern engines |  |
| [react-component/motion](https://github.com/react-component/motion) | 180 | TypeScript | 🎞️ Lifecycle-driven motion primitives for React enter, leave, and list animations. | A |
| [mathiasbynens/cssesc](https://github.com/mathiasbynens/cssesc) | 176 | HTML | A JavaScript library for escaping CSS strings and identifiers while generating the shortest possible ASCII-onl… |  |
| [inspect-js/object-inspect](https://github.com/inspect-js/object-inspect) | 161 | JavaScript | string representations of objects in node and the browser | A |
| [brophdawg11/remix-routers](https://github.com/brophdawg11/remix-routers) | 154 | TypeScript | A collection of UI library implementations of the Remix Router | A |
| [postcss/postcss-value-parser](https://github.com/postcss/postcss-value-parser) | 147 | JavaScript | Transforms css values into the tree |  |
| [react-component/checkbox](https://github.com/react-component/checkbox) | 132 | TypeScript | ☑️ A small, accessible checkbox primitive for React. | A |
| [colorjs/color-name](https://github.com/colorjs/color-name) | 128 | JavaScript | A JSON with CSS color names | A |
| [react-component/mentions](https://github.com/react-component/mentions) | 112 | TypeScript | 💬 React mentions textarea with searchable suggestions and keyboard navigation. | A |
| [react-component/rate](https://github.com/react-component/rate) | 98 | JavaScript | 📦 ⭐ Accessible React rating component with half-star and keyboard support. | A |
| [sindresorhus/binary-extensions](https://github.com/sindresorhus/binary-extensions) | 90 | JavaScript | List of binary file extensions | A |
| [s2-streamstore/replaya](https://github.com/s2-streamstore/replaya) | 88 | TypeScript | Self-hosted browser session replay built on S2 with live tailing | W |
| [omunite215/Project_3DPortfolio](https://github.com/omunite215/Project_3DPortfolio) | 84 | TypeScript | A modern 3D Developer Portfolio made using Three.js | A |
| [meituan/MT-Paotui-For-Client](https://github.com/meituan/MT-Paotui-For-Client) | 75 | Shell | 直接调用美团跑腿接口，帮你下单完成帮取送、帮忙、帮买的跑腿需求。 | W·W |
| [catamphetamine/react-responsive-ui](https://github.com/catamphetamine/react-responsive-ui) | 69 | JavaScript | Responsive React UI components | A |
| [react-component/overflow](https://github.com/react-component/overflow) | 65 | TypeScript | 📦 Auto collapse box util component | A |
| [sindresorhus/text-extensions](https://github.com/sindresorhus/text-extensions) | 61 | JavaScript | List of text file extensions | A |
| [tsvb/post-peek](https://github.com/tsvb/post-peek) | 57 | JavaScript | Read one post and leave. Chrome and Firefox extension that opens X and Bluesky post links in a popup, not the … | W |
| [component/path-to-regexp](https://github.com/component/path-to-regexp) | 52 | JavaScript | DEPRECATED use https://github.com/pillarjs/path-to-regexp | A |
| [bigpipe/assume](https://github.com/bigpipe/assume) | 44 | JavaScript | Expect-like assertions that works seamlessly in node and browsers | A |
| [react-component/input](https://github.com/react-component/input) | 44 | TypeScript | 📦 ⌨️ Low-level React input primitives for building polished text fields and textareas. | A |
| [react-component/tour](https://github.com/react-component/tour) | 44 | TypeScript | 🧭 Guided React tours with masks, target tracking, keyboard navigation, and custom panels. | A |
| [css-modules/postcss-modules-extract-imports](https://github.com/css-modules/postcss-modules-extract-imports) | 43 | JavaScript | A CSS Modules transform to extract local aliases for inline imports |  |
| [css-modules/postcss-modules-values](https://github.com/css-modules/postcss-modules-values) | 42 | JavaScript | Pass arbitrary constants between your module files |  |
| [brophdawg11/react-router-records](https://github.com/brophdawg11/react-router-records) | 41 | TypeScript | React Router View Transitions Demo | A |
| [TooTallNate/util-deprecate](https://github.com/TooTallNate/util-deprecate) | 38 | JavaScript | The Node.js `util.deprecate()` function with browser support |  |
| [react-component/textarea](https://github.com/react-component/textarea) | 33 | TypeScript | React Textarea | A |
| [css-modules/postcss-modules-local-by-default](https://github.com/css-modules/postcss-modules-local-by-default) | 27 | JavaScript | PostCSS plugin for css modules to local-scope classes and ids |  |
| [react-component/portal](https://github.com/react-component/portal) | 27 | TypeScript |  | A |
| [alexindigo/asynckit](https://github.com/alexindigo/asynckit) | 26 | JavaScript | Minimal async jobs utility library, with streams support | A |
| [css-modules/postcss-modules-scope](https://github.com/css-modules/postcss-modules-scope) | 26 | JavaScript | A CSS Modules transform to extract export statements from local-scope classes |  |
| [css-modules/icss-utils](https://github.com/css-modules/icss-utils) | 23 | JavaScript | Search & replace tokens during the linking stage of ICSS loading |  |
| [ant-design/react-slick](https://github.com/ant-design/react-slick) | 21 | JavaScript | React carousel component | A |
| [sudodoki/copy-button](https://github.com/sudodoki/copy-button) | 20 | JavaScript | Web component to copy target text/dom-node value to clipboard | A |
| [css-modules/generic-names](https://github.com/css-modules/generic-names) | 16 | JavaScript | Helper for building generic names, similar to webpack |  |
| [react-component/async-validator](https://github.com/react-component/async-validator) | 16 | TypeScript | ✅ Validate form asynchronous | A |
| [react-component/segmented](https://github.com/react-component/segmented) | 16 | TypeScript | 🧩 React segmented control for switching between compact options. | A |
| [martinheidegger/qs-iconv](https://github.com/martinheidegger/qs-iconv) | 10 | JavaScript | Character encoding for qs (and by extension: request) and querystring. | A |
| [JofunLiang/vue-best-practices](https://github.com/JofunLiang/vue-best-practices) | 7 | — | Vue 最佳实践 | W |
| [lisafeets/product_portfolio](https://github.com/lisafeets/product_portfolio) | 7 | JavaScript | A template for creating a product portfolio website for FREE! 📈 | A |
| [react-component/mini-decimal](https://github.com/react-component/mini-decimal) | 7 | TypeScript |  | A |
| [react-component/mutate-observer](https://github.com/react-component/mutate-observer) | 7 | TypeScript | 👁️ React wrapper and hook for observing DOM mutations with a typed MutationObserver API. | A |
| [component/toidentifier](https://github.com/component/toidentifier) | 6 | JavaScript | Convert a string of words to a JavaScript identifier | A |
| [react-component/qrcode](https://github.com/react-component/qrcode) | 6 | TypeScript | 🔳 React QR Code components for canvas and SVG rendering. | A |
| [codecrafs/materialdesign3](https://github.com/codecrafs/materialdesign3) | 3 | HTML | Beautifully integrates Material Design 3 and TailwindCSS. | W |
| [mk668a/css-anchor-kit](https://github.com/mk668a/css-anchor-kit) | 3 | TypeScript | Tooltips and popovers, positioned by the browser — not by JavaScript. | W |
| [wenbo0527/ai-diagnoser](https://github.com/wenbo0527/ai-diagnoser) | 1 | Python | AI 场景诊断器 · v22 链路 · 5 步追问 · FastAPI + Next.js | A |
| [AbdeslamEzzaghi/ui-shadcn](https://github.com/AbdeslamEzzaghi/ui-shadcn) | 0 | TypeScript | Beautifully designed components built with Radix UI and Tailwind CSS. | W |
| [ariswib/awesome-design-systems](https://github.com/ariswib/awesome-design-systems) | 0 | — | 💅🏻 ⚒ A collection of awesome design systems | W |
| [ntanwir10/design-resources-for-developers](https://github.com/ntanwir10/design-resources-for-developers) | 0 | — | Curated list of design and UI resources from stock photos, web templates, CSS frameworks, UI libraries, tools … | W |
| [amitrebala/amit-portfolio-nextjs](https://github.com/amitrebala/amit-portfolio-nextjs) | 0 | JavaScript | Product Manager Portfolio - Next.js version with case studies showcasing $760K+ revenue impact, AI-powered pla… | A |
| [wenbo0527/portal-shell](https://github.com/wenbo0527/portal-shell) | 0 | Vue | Portal Shell - Qiankun Micro Frontend Container | A |

### 🤖 Agent 框架 / 编排（127 个）

| 仓库 | ⭐ | 语言 | 简介 | 出现于 |
|:---|---:|:---|:---|:---|
| [obra/superpowers](https://github.com/obra/superpowers) | 318,718 | Shell | An agentic skills framework & software development methodology that works. | A·W·W |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | 304,684 | JavaScript | The agent harness performance optimization system. Skills, instincts, memory, security, and research-first dev… | A·W·W |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | 263,935 | Python | The agent that grows with you | W |
| [anthropics/skills](https://github.com/anthropics/skills) | 196,087 | Python | Public repository for Agent Skills | W·W |
| [ultraworkers/claw-code](https://github.com/ultraworkers/claw-code) | 194,762 | Rust | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyCodex — developed and maintained with no … | W |
| [Significant-Gravitas/AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) | 188,065 | Python | AutoGPT is the vision of accessible AI for everyone, to use and to build on. Our mission is to provide the too… | W·W |
| [langgenius/dify](https://github.com/langgenius/dify) | 161,295 | Python | Build Agentic workflows, RAG pipelines, with rich AI model and tool support on one collaborative workspace. De… | A·W |
| [anthropics/claude-code](https://github.com/anthropics/claude-code) | 155,931 | TypeScript | Claude Code is an agentic coding tool that lives in your terminal, understands your codebase, and helps you co… | A·W·W |
| [farion1231/cc-switch](https://github.com/farion1231/cc-switch) | 154,945 | Rust | A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode,DeepSeek Harness and more. Only… | W |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 150,463 | Python | An AI skill that provides design intelligence for building professional UI/UX across multiple platforms. | W |
| [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | 149,715 | Python | The agent engineering platform. | A·W·W |
| [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | 149,076 | Python | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into a queryable knowledge graph. A /graphif… | W |
| [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) | 122,864 | Python | TradingAgents: Multi-Agents LLM Financial Trading Framework | W |
| [browser-use/browser-use](https://github.com/browser-use/browser-use) | 121,239 | Python | Open-source Python library for AI browser agents, plus Browser Use Cloud: stealth browsers and a hosted agent … | W |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 118,356 | JavaScript | Production-grade engineering skills for AI coding agents. |  |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 116,957 | JavaScript | Agent skills that give coding agents taste: art direction, reference images and a browser check instead of gen… | A·W |
| [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | 114,377 | TypeScript | The open-source app everyone uses to manage agents at work | W |
| [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) | 108,874 | TypeScript | An open-source AI agent that brings the power of Gemini directly into your terminal. | W |
| [nexu-io/open-design](https://github.com/nexu-io/open-design) | 107,946 | TypeScript | The 1st Collaborative AI Design Agent Workspace. Local-first and open source. Create motion, prototypes, websi… | W |
| [infiniflow/ragflow](https://github.com/infiniflow/ragflow) | 94,264 | Go | RAGFlow is an agent-native database: a Retrieval-Augmented Generation (RAG) engine that grew into context infr… | W |
| [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) | 87,452 | Python | Official Crawl4AI Cloud: a hosted web scraping, extraction, and search API for AI agents. Free API key, 1,000 … | W |
| [666ghj/MiroFish](https://github.com/666ghj/MiroFish) | 85,775 | Python | A Simple and Universal Swarm Intelligence Engine, Predicting Anything. 简洁通用的群体智能引擎，预测万物 | W |
| [lobehub/lobehub](https://github.com/lobehub/lobehub) | 85,650 | TypeScript | 🤯 LobeHub - Super-Agents on Your Team. Add super-agents to the chats your team already uses.They take on work … | W |
| [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | 85,408 | Python | An open-source long-horizon SuperAgent harness that researches, codes, and creates. With the help of sandboxes… | A·W·W |
| [opendatalab/MinerU](https://github.com/opendatalab/MinerU) | 83,757 | Python | Transforms complex documents like PDFs and Office docs into LLM-ready markdown/JSON for your Agentic workflows… | W |
| [shareAI-lab/learn-claude-code](https://github.com/shareAI-lab/learn-claude-code) | 80,494 | Python | Bash is all you need -  A nano claude code–like 「agent harness」, built from 0 to 1 | W |
| [daytonaio/daytona](https://github.com/daytonaio/daytona) | 71,311 | — | Daytona is a Secure and Elastic Infrastructure for Running AI-Generated Code | W |
| [code-yeongyu/oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent) | 70,954 | TypeScript | OmO: Just type "mass ulw" keyword with your prompt. Now you are the master of graph engineering. | W |
| [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) | 69,117 | HTML | from vibe coding to agentic engineering - practice makes claude perfect | W |
| [openinterpreter/openinterpreter](https://github.com/openinterpreter/openinterpreter) | 68,896 | Rust | A coding agent for open models like Kimi K3 and GLM 5.3 | W |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 68,171 | Python | AI agent skill that researches any topic across Reddit, X, YouTube, HN, Polymarket, and the web - then synthes… | W |
| [microsoft/autogen](https://github.com/microsoft/autogen) | 61,876 | Python | A programming framework for agentic AI | A |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 60,998 | Python | Framework for orchestrating role-playing, autonomous AI agents. By fostering collaborative intelligence, CrewA… | A |
| [bojieli/ai-agent-book](https://github.com/bojieli/ai-agent-book) | 58,378 | Python | 《深入理解 AI Agent：设计原理与工程实践》（李博杰 著）开源主仓库：全书正文、编译版 PDF 与按章配套代码 | A·W·W |
| [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | 58,174 | Python | A hand-picked collection of the finest of resources for the most awesome of agents, Claude Code, the undispute… | W |
| [AntonOsika/gpt-engineer](https://github.com/AntonOsika/gpt-engineer) | 54,955 | Python | CLI platform to experiment with codegen. Precursor to: https://lovable.dev | W |
| [VoltAgent/awesome-openclaw-skills](https://github.com/VoltAgent/awesome-openclaw-skills) | 53,831 | — | The awesome collection of OpenClaw skills. 5,400+ skills filtered and categorized from the official OpenClaw S… | W |
| [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | 52,045 | Rust | Browser automation CLI for AI agents | W |
| [HKUDS/nanobot](https://github.com/HKUDS/nanobot) | 50,129 | Python | Your lightweight open-source personal agent. | W |
| [zhayujie/CowAgent](https://github.com/zhayujie/CowAgent) | 47,956 | Python | Open-source personal AI assistant & Agent Harness. Plans tasks, runs tools and skills, self-evolves with memor… | W |
| [siyuan-note/siyuan](https://github.com/siyuan-note/siyuan) | 47,264 | TypeScript | An open-source, privacy-first, self-hosted knowledge workspace where humans and AI agents work together 开源、隐私优… | W |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 45,039 | Python | Build resilient agents. | A·W |
| [THU-MAIC/OpenMAIC](https://github.com/THU-MAIC/OpenMAIC) | 43,758 | TypeScript | Open Multi-Agent Interactive Classroom — Get an immersive, multi-agent learning experience in just one click | W |
| [volcengine/OpenViking](https://github.com/volcengine/OpenViking) | 42,316 | Python | Self-evolving Context Database for AI Agents. Unify Agent Memory, Knowledge RAG and Skills. | W |
| [Yeachan-Heo/oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode) | 40,876 | TypeScript | Teams-first Multi-agent orchestration for Claude Code | W |
| [khoj-ai/khoj](https://github.com/khoj-ai/khoj) | 38,150 | Python | Your AI second brain. Self-hostable. Get answers from the web or your docs. Build custom agents, schedule auto… | W |
| [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) | 37,249 | — | A curated collection of 1000+ agent skills from official dev teams and the community, compatible with Claude C… | W |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | 34,209 | JavaScript | Vercel's official collection of agent skills | W |
| [tirth8205/code-review-graph](https://github.com/tirth8205/code-review-graph) | 32,805 | Python | Local-first code intelligence graph for MCP and CLI. Builds a persistent map of your codebase so AI coding too… | W |
| [googleworkspace/cli](https://github.com/googleworkspace/cli) | 32,353 | Rust | Google Workspace CLI — one command-line tool for Drive, Gmail, Calendar, Sheets, Docs, Chat, Admin, and more. … | W |
| [stanford-oval/storm](https://github.com/stanford-oval/storm) | 31,902 | Python | An LLM-powered knowledge curation system that researches a topic and generates a full-length report with citat… | W |
| [e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) | 30,961 | — | A list of AI autonomous agents | A·W |
| [labring/FastGPT](https://github.com/labring/FastGPT) | 30,046 | TypeScript | FastGPT is a knowledge-based platform built on the LLMs, offers a comprehensive suite of out-of-the-box capabi… | A·W |
| [alibaba/page-agent](https://github.com/alibaba/page-agent) | 29,699 | TypeScript | JavaScript in-page GUI agent. Control web interfaces with natural language. | A·W·W |
| [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) | 28,099 | Shell | Persistent file-based planning for AI coding agents and long-running tasks. Crash-proof markdown plans, sessio… | W |
| [phuryn/pm-skills](https://github.com/phuryn/pm-skills) | 28,065 | — | PM Skills Marketplace: 100+ agentic skills, commands, and plugins — from discovery to strategy, execution, lau… | A·W·W |
| [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) | 27,614 | TypeScript |  | W |
| [VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents) | 26,605 | Shell | A collection of 100+ specialized Claude Code subagents covering a wide range of development use cases | W |
| [vanna-ai/vanna](https://github.com/vanna-ai/vanna) | 23,798 | Python | 🤖 Chat with your SQL database 📊. Accurate Text-to-SQL Generation via LLMs using Agentic Retrieval 🔄. | A·W·W |
| [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills) | 22,320 | Python | 数字生命卡兹克开源的 AI Skills 合集 \| Agent Skills: leader（帮你定义目标）, neat-freak 洁癖, hv-analysis, khazix-writer & more — Cl… | A·W |
| [openai/swarm](https://github.com/openai/swarm) | 22,146 | Python | Educational framework exploring ergonomic, lightweight multi-agent orchestration. Managed by OpenAI Solution t… | A |
| [eosphoros-ai/DB-GPT](https://github.com/eosphoros-ai/DB-GPT) | 20,303 | Python | open-source agentic AI data assistant for the next generation of AI + Data products. | A·W |
| [gastownhall/gastown](https://github.com/gastownhall/gastown) | 18,816 | Go | Gas Town - multi-agent workspace manager | W |
| [HKUDS/OpenHarness](https://github.com/HKUDS/OpenHarness) | 16,222 | Python | "OpenHarness: Open Agent Harness with a Built-in Personal Agent--Ohmo!" |  |
| [datahub-project/datahub](https://github.com/datahub-project/datahub) | 12,990 | Python | The Context Platform for your Data and AI Stack | A·W |
| [MemTensor/MemOS](https://github.com/MemTensor/MemOS) | 12,418 | TypeScript | Self-evolving memory OS for LLM & AI Agents: ultra-persistent memory, hybrid-retrieval, and cross-task skill r… | A·W·W |
| [nexu-io/openmotion](https://github.com/nexu-io/openmotion) | 10,072 | TypeScript | The open-source Claude Motion & CapCut alternative. Turn a reference video into editable motion graphics with … | A·W |
| [WenyuChiou/awesome-agentic-ai-zh](https://github.com/WenyuChiou/awesome-agentic-ai-zh) | 8,791 | Python | A trilingual (繁中 / English / 简中) learning roadmap for agentic AI: from LLM basics to multi-agent systems, with… | A·W |
| [deanpeters/Product-Manager-Skills](https://github.com/deanpeters/Product-Manager-Skills) | 8,046 | Python | Product Management skills framework built on battle-tested methods for Claude Code, Cowork, Codex, and AI agen… | A·W·W |
| [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | 7,528 | Python | A full-stack AI Red Teaming platform securing AI ecosystems via Agent Scan, Skills Scan, MCP scan, AI Infra sc… | A |
| [uditgoenka/autoresearch](https://github.com/uditgoenka/autoresearch) | 6,844 | Shell | Claude Autoresearch Skill — Autonomous goal-directed iteration for Claude Code. Inspired by Karpathy's autores… | A·W·W |
| [datawhalechina/vibe-vibe](https://github.com/datawhalechina/vibe-vibe) | 6,250 | Dockerfile | AI for All: The First Systematic Vibe Coding Tutorial \| From Zero to Full-Stack, Bring Your Ideas to Life \| … | A·W |
| [OpenSenseNova/SenseNova-Skills](https://github.com/OpenSenseNova/SenseNova-Skills) | 6,082 | JavaScript | Modular SenseNova skills for building AI-powered office assistants and productivity workflows | W |
| [weave-os/router](https://github.com/weave-os/router) | 5,625 | Go | Model router for agentic systems. Routes every prompt to the right model in <50ms. Cut costs 40-70% with just … | W |
| [FareedKhan-dev/all-agentic-architectures](https://github.com/FareedKhan-dev/all-agentic-architectures) | 4,759 | Jupyter Notebook | 35 production-grade agentic AI architectures (Reflexion, LATS, GraphRAG, MemGPT, Voyager, BrowserAgent, ...) —… | A·W |
| [Ontos-AI/knowhere](https://github.com/Ontos-AI/knowhere) | 4,047 | Python | Knowhere extracts, parses, and outputs structured chunks ready for AI Agents and RAG. | A·W |
| [NVIDIA/skills](https://github.com/NVIDIA/skills) | 4,021 | Python | Agent Skills for NVIDIA products — install into Claude Code, Codex, and other coding agents to run Physical AI… | W |
| [simonlin1212/TradingAgents-astock](https://github.com/simonlin1212/TradingAgents-astock) | 3,989 | Python | A股多Agent投研框架 — 适配A股数据源(龙虎榜/游资/解禁等)，7位分析师基于A股规则的辩论决策，基于TradingAgents深度改造，适配大A。A-share multi-agent investment re… | A·W |
| [THUDM/AgentBench](https://github.com/THUDM/AgentBench) | 3,826 | Python | A Comprehensive Benchmark to Evaluate LLMs as Agents (ICLR'24) | A·W |
| [supabase/agent-skills](https://github.com/supabase/agent-skills) | 3,096 | TypeScript | Agent Skills to help developers using AI agents with Supabase | W |
| [DenisSergeevitch/agents-best-practices](https://github.com/DenisSergeevitch/agents-best-practices) | 2,434 | — | Provider-neutral Agent Skill for Codex, Claude Code, and agentic harness design. | A·W |
| [future-agi/future-agi](https://github.com/future-agi/future-agi) | 2,282 | Python | Open-source, end-to-end platform for evaluating, observing, and improving LLM and AI agent applications. Traci… | A·W |
| [aattaran/deepclaude](https://github.com/aattaran/deepclaude) | 2,281 | JavaScript | Use Claude Code's autonomous agent loop with DeepSeek V4 Pro, OpenRouter, or any Anthropic-compatible backend.… | A·W |
| [GammaLabTechnologies/harmonist](https://github.com/GammaLabTechnologies/harmonist) | 2,235 | Python | Portable AI agent orchestration with mechanical protocol enforcement. 186 agents, zero runtime dependencies. | A·W |
| [crshdn/mission-control](https://github.com/crshdn/mission-control) | 2,160 | TypeScript | The world's first Autonomous Product Engine (APE): AI agents research your market, generate features, and ship… | A·W |
| [OpenOSINT/OpenOSINT](https://github.com/OpenOSINT/OpenOSINT) | 1,941 | Python | Open-source OSINT agent: 21 public-source tools behind natural-language chat, an MCP server and a Claude Code … | A·W |
| [langchain-ai/open-agent-platform](https://github.com/langchain-ai/open-agent-platform) | 1,895 | TypeScript | An open-source, no-code agent building platform. | W |
| [trevin-creator/autoresearch-mlx](https://github.com/trevin-creator/autoresearch-mlx) | 1,893 | Python | Apple Silicon (MLX) port of Karpathy's autoresearch — autonomous AI research loops on Mac, no PyTorch required… | A·W·W |
| [NirDiamant/Agent_Memory_Techniques](https://github.com/NirDiamant/Agent_Memory_Techniques) | 1,144 | Jupyter Notebook | Agent memory for LLMs: 30 runnable Jupyter notebooks covering conversation buffers, vector stores, knowledge g… | A·W |
| [RecursiveMAS/RecursiveMAS](https://github.com/RecursiveMAS/RecursiveMAS) | 990 | Python | [NeurIPS 2026] Recursive Multi-Agent Systems | A·W |
| [china-qijizhifeng/agentic-harness-engineering](https://github.com/china-qijizhifeng/agentic-harness-engineering) | 976 | Python | Official AHE code — Agentic Harness Engineering: observability-driven automatic evolution of coding-agent harn… | A·W |
| [Dicklesworthstone/claude_code_agent_farm](https://github.com/Dicklesworthstone/claude_code_agent_farm) | 923 | Shell | Orchestration framework for running 20+ Claude Code agents in parallel: automated bug fixing, best-practices s… | A·W |
| [KevRojo/Dulus](https://github.com/KevRojo/Dulus) | 746 | Python | Dulus Ai — Agentic AI, 100% cache hit rate, Dulus is made to save you money [Gui, Web, Cli, Telegram, 2,000 MC… | A·W |
| [shannhk/hermes-agent-control-room](https://github.com/shannhk/hermes-agent-control-room) | 740 | Shell | Control Room-first template for managing Hermes agents from one VPS agent to specialist teams and orchestrated… | A·W |
| [mgechev/skillgrade](https://github.com/mgechev/skillgrade) | 738 | TypeScript | "Unit tests" for your agent skills | A·W |
| [swarmclawai/swarmclaw](https://github.com/swarmclawai/swarmclaw) | 712 | TypeScript | Open-source self-hosted AI agent runtime and multi-agent framework for autonomous agent swarms. Agent memory, … | A·W |
| [jmerelnyc/Photo-agents](https://github.com/jmerelnyc/Photo-agents) | 650 | Python | Autonomous self-evolving agents. Vision-grounded layered memory and self-written skills for LLM agents that op… | A·W |
| [HoangNguyen0403/agent-skills-standard](https://github.com/HoangNguyen0403/agent-skills-standard) | 586 | TypeScript | A collection of Agent Skills Standard and Best Practice for Programming Languages, Frameworks that help our AI… | A·W |
| [Callous-0923/agent-study](https://github.com/Callous-0923/agent-study) | 553 | HTML | 36章AI Agent全栈课程：从ReAct循环到Claude Code逆向、MCP/A2A协议、RAG、DSPy、生产可观测性——全部为可运行Python文件。 | A·W |
| [vibeeval/vibecosystem](https://github.com/vibeeval/vibecosystem) | 550 | C# | Profile-based coding runtime for Claude Code and Codex. Lean core; opt-in quality, context, memory, orchestrat… | A·W |
| [razzant/claudexor](https://github.com/razzant/claudexor) | 525 | TypeScript | Multi-harness control plane for Claude Code, Codex, Cursor, and OpenCode: quota-aware rotation across multiple… | A |
| [huawei-csl/KVarN](https://github.com/huawei-csl/KVarN) | 521 | Python | KVarN is a native vLLM KV-cache quantization backend for your agents: 3-5x more context, throughput above FP16… | W |
| [Dokhacgiakhoa/Agent-Skills-4-Vibe-Coding-CLI](https://github.com/Dokhacgiakhoa/Agent-Skills-4-Vibe-Coding-CLI) | 515 | Python |  | A·W |
| [AgentSkillOS/SkillAnything](https://github.com/AgentSkillOS/SkillAnything) | 482 | Python | Making ANY Software Skill-Native -- Auto-generate production-ready AI Agent Skills for Claude Code, OpenClaw, … | A·W |
| [NyxFoundation/speca](https://github.com/NyxFoundation/speca) | 463 | Python | SPECA: Specification-to-Checklist Agentic Auditing Framework | A·W |
| [shawn0728/OpenSearch-VL](https://github.com/shawn0728/OpenSearch-VL) | 312 | Python | 🔍 OpenSearch-VL provides a fully open recipe for training strong multimodal deep search agents through high-qu… | A·W |
| [InternScience/ResearchClawBench](https://github.com/InternScience/ResearchClawBench) | 280 | Jupyter Notebook | 🦞 ResearchClawBench: Evaluating AI Agents for Automated Research from Re-Discovery to New-Discovery | A |
| [avivl/claude-007-agents](https://github.com/avivl/claude-007-agents) | 271 | JavaScript | 🤖 A unified AI agent orchestration system featuring 10's of specialized agents across 14 categories for modern… | A·W |
| [smaramwbc/statewave](https://github.com/smaramwbc/statewave) | 266 | Python | Open-source memory runtime for AI agents — reproducible, provenance-tagged context bundles instead of query-ti… | A·W |
| [Digidai/product-manager-skills](https://github.com/Digidai/product-manager-skills) | 205 | Shell | PM skill for Claude Code, Codex, Cursor, and Windsurf: diagnose SaaS metrics, critique PRDs, plan roadmaps, ru… | W |
| [vestauth/vestauth](https://github.com/vestauth/vestauth) | 171 | JavaScript | auth for agents–from the creator of `dotenv` and `dotenvx` | A |
| [JayLZhou/Awesome-Agent-Skills](https://github.com/JayLZhou/Awesome-Agent-Skills) | 157 | — |  | A·W |
| [OpenDCAI/AgentFlow](https://github.com/OpenDCAI/AgentFlow) | 144 | Python | The First Unified Agent Data Synthesis Framework for Custom Agentic Task with all-in-one envrionment | A·W·W |
| [hoangsonww/AI-Agents-Orchestrator](https://github.com/hoangsonww/AI-Agents-Orchestrator) | 101 | Python | 🪈 Intelligent orchestration system that coordinates multiple AI coding assistants (Claude, Codex, Gemini CLI, … | A·W |
| [jiangmuran/claude-image](https://github.com/jiangmuran/claude-image) | 88 | Python | 教 Claude Code/Codex 真正用好 gpt-image-2 的 skill 包 · Drop-in skill teaching agents to actually use GPT Image 2 — i… | A·W |
| [acnlabs/OpenPersona](https://github.com/acnlabs/OpenPersona) | 59 | Jupyter Notebook | OpenPersona — Open four-layer AI persona framework. Create, compose, and orchestrate AI personas with Soul / B… | A |
| [DiveWind/soul-agent](https://github.com/DiveWind/soul-agent) | 36 | Python | 赋予openclaw持久的灵魂：多层次的人格、心跳驱动的日常生活以及不断发展的关系记忆，从而实现栩栩如生的陪伴。openclaw skill that gives agents a persistent soul: la… | A |
| [varmabudharaju/agent-pd](https://github.com/varmabudharaju/agent-pd) | 24 | Python | A police department for your Claude Code agents — a logging-only hook + CLI that audits the main agent and eve… | W |
| [yfge/TalkReplay](https://github.com/yfge/TalkReplay) | 22 | TypeScript | The only tool that replays Claude, Codex, Cursor, AND Gemini AI coding sessions in one unified UI. Vibe coding… | A·W |
| [wpank/ai](https://github.com/wpank/ai) | 12 | Python | A curated collection of 115 skills, 16 agents, and 48 commands for Claude Code and Cursor. | W |
| [huajielong/skill-evaluator](https://github.com/huajielong/skill-evaluator) | 7 | Shell | Your AI agent skill doctor - 5-dimension scoring + security gate + leaderboard | A |
| [jerryjiao/knowflow](https://github.com/jerryjiao/knowflow) | 4 | JavaScript | Agent-native Markdown knowledge workspace: capture URLs and notes, organize them into linked wikis with your A… |  |
| [dzgdp888/ai-dev-team](https://github.com/dzgdp888/ai-dev-team) | 2 | — | A multi-agent AI development team powered by Claude Code — PM, architect, frontend, backend, QA, and deploy ag… | A·W |
| [tobiassved/openclaw-best-practices](https://github.com/tobiassved/openclaw-best-practices) | 2 | — | Comprehensive security and best practices guide for deploying AI agents with OpenClaw. Covers configuration, a… | A·W |
| [kledidoda/skill-evolution](https://github.com/kledidoda/skill-evolution) | 2 | — | Enable AI agents to autonomously create, evaluate, and evolve skills across any marketplace without user inter… | A |
| [shalin4788/shalin-gosalia-portfolio](https://github.com/shalin4788/shalin-gosalia-portfolio) | 1 | HTML | Lead AI Product Manager \| Industrializing GenAI & Agentic RAG for Enterprise Fintech. Proven track record of … | A·W |
| [SilentFlower/vibecoding-bench](https://github.com/SilentFlower/vibecoding-bench) | 1 | Python | Vibe-coding benchmark for Claude Code: containerized runs with per-account isolation, transparent SOCKS5 + TLS… | A |

### 🧠 记忆 / 上下文 / Skills（62 个）

| 仓库 | ⭐ | 语言 | 简介 | 出现于 |
|:---|---:|:---|:---|:---|
| [mattpocock/skills](https://github.com/mattpocock/skills) | 326,002 | Shell | Skills for Real Engineers. Straight from my .agents directory. | W |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | 233,754 | — | A single CLAUDE.md file to improve Claude Code behavior, derived from Andrej Karpathy's observations on LLM co… | A·W·W |
| [f/prompts.chat](https://github.com/f/prompts.chat) | 177,678 | MDX | f.k.a. Awesome ChatGPT Prompts. Share, discover, and collect prompts from the community. Free and open source … | W |
| [Snailclimb/JavaGuide](https://github.com/Snailclimb/JavaGuide) | 159,592 | JavaScript | Java 面试 & 后端通用面试指南，覆盖计算机基础、数据库、分布式、高并发、系统设计与 AI 应用开发 | W |
| [open-webui/open-webui](https://github.com/open-webui/open-webui) | 158,861 | Svelte | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) | W |
| [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) | 144,882 | Python | 100+ AI Agents, Agent Skills and RAG Apps - Free and Open Source. | W |
| [x1xhlol/system-prompts-and-models-of-ai-tools](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools) | 144,715 | — | FULL Augment Code, Claude Code, Cluely, CodeBuddy, Comet, Cursor, Devin AI, Junie, Kiro, Leap.new, Lovable, Ma… | W |
| [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners) | 123,685 | Jupyter Notebook | 21 Lessons, Get Started Building with Generative AI | W |
| [supabase/supabase](https://github.com/supabase/supabase) | 115,073 | TypeScript | The Postgres development platform. Supabase gives you a dedicated Postgres database to build your web, mobile,… | W |
| [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) | 97,771 | — | A collection of MCP servers. | W |
| [vllm-project/vllm](https://github.com/vllm-project/vllm) | 97,055 | Python | A high-throughput and memory-efficient inference and serving engine for LLMs | A·W·W |
| [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | 92,777 | Python | Turn any PDF or image document into structured data for your AI. A powerful, lightweight OCR toolkit that brid… | W |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | 92,059 | TypeScript | Model Context Protocol Reference Servers | W |
| [mlabonne/llm-course](https://github.com/mlabonne/llm-course) | 85,129 | — | Course to get into Large Language Models (LLMs) with roadmaps and Colab notebooks. | W |
| [pathwaycom/serviette](https://github.com/pathwaycom/serviette) | 58,708 | Python | A no-code RAG server that keeps answers in sync with your documents. Works with 8 vector databases. Built on P… | W |
| [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | 57,714 | TypeScript | Chrome DevTools for coding agents | A |
| [zylon-ai/private-gpt](https://github.com/zylon-ai/private-gpt) | 57,641 | Python | Complete API layer for private AI applications on local models: RAG, skills, tools, MCP, text-to-sql, and more… | W |
| [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | 55,443 | Python | Breakthrough Method for Agile Ai Driven Development | A·W |
| [danielmiessler/Fabric](https://github.com/danielmiessler/Fabric) | 44,647 | Go | Fabric is an open-source framework for augmenting humans using AI. It provides a modular system for solving sp… | W |
| [langfuse/langfuse](https://github.com/langfuse/langfuse) | 37,508 | TypeScript | 🪢 Open source AI engineering platform: AI Gateway, agent observability, evals, and prompt/skill management, bu… | A·W |
| [OtterMind/Chat2DB](https://github.com/OtterMind/Chat2DB) | 28,364 | Java | Chat2DB is a free, cross-platform, local-first database client and SQL workspace for developers, DBAs, analyst… | A·W |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | 27,333 | TypeScript | Test your prompts, agents, and RAGs. Red teaming/pentesting/vulnerability scanning for AI. Compare performance… | A·W |
| [deepseek-ai/DeepSeek-OCR](https://github.com/deepseek-ai/DeepSeek-OCR) | 24,173 | Python | Contexts Optical Compression | W |
| [nashsu/llm_wiki](https://github.com/nashsu/llm_wiki) | 21,702 | TypeScript | LLM Wiki is a cross-platform desktop application that turns your documents into an organized, interlinked know… | W |
| [Canner/WrenAI](https://github.com/Canner/WrenAI) | 18,306 | Python | GenBI (Generative BI) for AI agents, an open-source, governed text-to-SQL through an open context layer that t… | A·W |
| [stackblitz/bolt.new](https://github.com/stackblitz/bolt.new) | 16,599 | TypeScript | Prompt, run, edit, and deploy full-stack web applications. -- bolt.new -- Help Center: https://support.bolt.ne… | A·W |
| [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) | 16,343 | Python | Supercharge Your LLM Application Evaluations 🚀 | A·W |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | 7,353 | TypeScript | Agent Skills | W |
| [dataease/SQLBot](https://github.com/dataease/SQLBot) | 7,159 | JavaScript | 🔥 基于大模型和 RAG 的智能问数系统，对话式数据分析神器。Text-to-SQL Generation via LLMs using RAG. | A·W |
| [mgechev/skills-best-practices](https://github.com/mgechev/skills-best-practices) | 2,296 | Python | Write professional-grade skills for agents, validate them using LLMs, and maintain a lean context window. | A·W |
| [lilianweng/stock-rnn](https://github.com/lilianweng/stock-rnn) | 2,003 | Python | Predict stock market prices using RNN model with multilayer LSTM cells + optional multi-stock embeddings. | W |
| [yinqiwen/ardb](https://github.com/yinqiwen/ardb) | 1,845 | C++ | A redis protocol compatible nosql,  it support multiple storage engines as backend like Google's LevelDB, Face… | W |
| [nduckmink/arkon](https://github.com/nduckmink/arkon) | 1,525 | Python | Arkon: Enterprise AI Knowledge Hub & MCP Server. Self-hosted knowledge base for teams to manage RAG contexts, … | A·W |
| [icflorescu/mantine-datatable](https://github.com/icflorescu/mantine-datatable) | 1,263 | TypeScript | The table component for your Mantine data-rich applications, supporting asynchronous data loading, column sort… | W |
| [mcollina/fastq](https://github.com/mcollina/fastq) | 1,141 | JavaScript | Fast, in memory work queue |  |
| [react-component/upload](https://github.com/react-component/upload) | 804 | TypeScript | 📤 Low-level React upload primitive for Ajax, drag, paste, directory, and custom requests. | A |
| [senlindesign/taste-skill](https://github.com/senlindesign/taste-skill) | 476 | JavaScript | Claude Code skill — reverse-engineer any website's design taste: concrete tokens + opinionated trade-offs (WHY… | A |
| [DEEP-JLU/Awesome-Graph-Engineering](https://github.com/DEEP-JLU/Awesome-Graph-Engineering) | 406 | — | A Survey on Ontology Engineering, Graph Engineering, Loop Engineering, Harness Engineering, Context Engineerin… | W |
| [wechatpay-apiv3/wechatpay-skills](https://github.com/wechatpay-apiv3/wechatpay-skills) | 375 | Python | 微信支付Skills | W·W |
| [tachikomared/character-animation-creator-skill](https://github.com/tachikomared/character-animation-creator-skill) | 371 | Python | Character Animation Creator Skill for Codex and GPT Web Agent — generates game-ready animations and sprites fr… | A·W |
| [axtonliu/ai-pair](https://github.com/axtonliu/ai-pair) | 354 | — | Coordinate multiple AI models (Claude + GPT + Gemini) as a heterogeneous team. One creates, two review. A Clau… | A·W |
| [jolibrain/colette](https://github.com/jolibrain/colette) | 302 | HTML | Multimodal RAG to search and interact locally with technical documents of any kind | W |
| [NetEase/skills](https://github.com/NetEase/skills) | 268 | Python | agent skills | W·W |
| [hypersocialinc/shots](https://github.com/hypersocialinc/shots) | 252 | JavaScript | Claude Code/Agent Skill for making App Store screenshots with GPT Image 2 that you can upload. Give it your Ap… | A·W |
| [ElemeFE/obsolete-webpack-plugin](https://github.com/ElemeFE/obsolete-webpack-plugin) | 185 | JavaScript | 🌈 A Webpack plugin generates a browser-side standalone script that detects browser compatibility based on `Bro… | A |
| [antirez/redis](https://github.com/antirez/redis) | 170 | C | Redis is an in-memory database that persists on disk. The data model is key-value, but many different kind of … | W |
| [slhleosun/EvoClaw](https://github.com/slhleosun/EvoClaw) | 84 | Python | Structured SOUL evolution framework for AI agents — experience, reflection, governed identity updates, and vis… | A |
| [prisma/skills](https://github.com/prisma/skills) | 81 | — |  | W |
| [Shivam-Sharma-1/3D-Portfolio](https://github.com/Shivam-Sharma-1/3D-Portfolio) | 65 | JavaScript | 3D Portfolio is my personal portfolio website created using Next.js, Tailwind CSS, Three.js, React Three Fiber… | A |
| [virgo777/buddyme](https://github.com/virgo777/buddyme) | 62 | Python | Lightweight agent framework with layered personality evolution, three-tier skill loading and heartbeat memory … | A·W |
| [ctxd-dev/ctxd](https://github.com/ctxd-dev/ctxd) | 55 | Python | Open-source context infrastructure for agents. Sync changes, inspect paths and read current source content thr… | A·W |
| [Shamim-Al-Mamun/Modern-Portfolio-NextJS-Framer-Motion](https://github.com/Shamim-Al-Mamun/Modern-Portfolio-NextJS-Framer-Motion) | 23 | JavaScript | Modern Portfolio is a sleek, interactive, and high-performance developer portfolio template built using Next.j… | A |
| [alexwwang/aristotle](https://github.com/alexwwang/aristotle) | 18 | TypeScript | 🦉 OpenCode skill — error reflection & 5-Why root-cause learning agent | W |
| [cdy1315732/platform-admin-prototype](https://github.com/cdy1315732/platform-admin-prototype) | 15 | TypeScript | Vue 3 component system and Codex Skill for interactive PC admin prototypes | A·W |
| [cyj4578/chen-skillshub](https://github.com/cyj4578/chen-skillshub) | 14 | Shell | 自创自用的skills。 | W |
| [react-component/context](https://github.com/react-component/context) | 9 | TypeScript |  | A |
| [AnupamKumar-1/Hoovik](https://github.com/AnupamKumar-1/Hoovik) | 8 | JavaScript | Hoovik: Distributed meeting intelligence platform with WebRTC peer-to-peer video, real-time multimodal emotion… | W |
| [alexwwang/tdd-pipeline](https://github.com/alexwwang/tdd-pipeline) | 5 | — | A rigorous 7-phase TDD development workflow skill: 5 creation phases with Ralph-loop review + Phase 6 validati… | W |
| [sgoedecke/skills](https://github.com/sgoedecke/skills) | 4 | Python |  | W |
| [wenbo0527/history-footnote-engine](https://github.com/wenbo0527/history-footnote-engine) | 2 | Python | 📜 C 端 AI 体验产品 · LLM + SKILL 编排 + 知识库 + 多层兜底 · v1→v2.10 完整迭代 · 291 次提交 | A |
| [hamodywe/Cursor-Windsurf-Mastery-Handbook](https://github.com/hamodywe/Cursor-Windsurf-Mastery-Handbook) | 0 | — | A professional mastery handbook for production-grade AI-assisted development with Cursor & Windsurf. Covers re… | A·W |
| [wenbo0527/wiki-knowledge-base](https://github.com/wenbo0527/wiki-knowledge-base) | 0 | Python | Wiki知识库 - 尼克·弗瑞出品 | A·W·W |

### 📚 教程 / 书籍 / 学习（50 个）

| 仓库 | ⭐ | 语言 | 简介 | 出现于 |
|:---|---:|:---|:---|:---|
| [codecrafters-io/build-your-own-x](https://github.com/codecrafters-io/build-your-own-x) | 563,185 | Markdown | Master programming by recreating your favorite technologies from scratch. | W |
| [sindresorhus/awesome](https://github.com/sindresorhus/awesome) | 538,037 | — | 😎 Awesome lists about all kinds of interesting topics [NOTE: Pull requests are temporarily disabled until I ha… | W |
| [jwasham/coding-interview-university](https://github.com/jwasham/coding-interview-university) | 364,451 | — | A complete computer science study plan to become a software engineer. | W |
| [vinta/awesome-python](https://github.com/vinta/awesome-python) | 335,275 | Python | The definitive list that answers "I want to do X in Python, which tool should I use?" | W |
| [practical-tutorials/project-based-learning](https://github.com/practical-tutorials/project-based-learning) | 289,865 | Python | Curated list of project-based tutorials | W |
| [trekhleb/javascript-algorithms](https://github.com/trekhleb/javascript-algorithms) | 196,734 | JavaScript | 📝 Algorithms and data structures implemented in JavaScript with explanations and links to further readings | W |
| [huggingface/transformers](https://github.com/huggingface/transformers) | 169,085 | Python | 🤗 Transformers: the model-definition framework for state-of-the-art machine learning models in text, vision, a… | W |
| [AUTOMATIC1111/stable-diffusion-webui](https://github.com/AUTOMATIC1111/stable-diffusion-webui) | 165,322 | Python | Stable Diffusion web UI | W |
| [yangshun/tech-interview-handbook](https://github.com/yangshun/tech-interview-handbook) | 143,309 | TypeScript | Curated coding interview preparation materials for busy software engineers | A·W |
| [labuladong/fucking-algorithm](https://github.com/labuladong/fucking-algorithm) | 136,064 | Markdown | Crack LeetCode, not only how, but also why. | W |
| [krahets/hello-algo](https://github.com/krahets/hello-algo) | 132,364 | Python | 《Hello 算法》：动画图解、一键运行的数据结构与算法教程。支持简中、繁中、English、日本語，提供 Python, Java, C++, C, C#, JS, Go, Swift, Rust, Ruby, Kot… | W |
| [goldbergyoni/nodebestpractices](https://github.com/goldbergyoni/nodebestpractices) | 105,745 | Dockerfile | ✅ The Node.js best practices list (July 2026) | W |
| [fastapi/fastapi](https://github.com/fastapi/fastapi) | 104,812 | Python | FastAPI framework, high performance, easy to learn, fast to code, ready for production | W |
| [microsoft/ML-For-Beginners](https://github.com/microsoft/ML-For-Beginners) | 92,258 | Jupyter Notebook | 12 weeks, 26 lessons, 52 quizzes, classic Machine Learning for all | W |
| [MunGell/awesome-for-beginners](https://github.com/MunGell/awesome-for-beginners) | 91,489 | — | A list of awesome beginners-friendly projects. | W |
| [ByteByteGoHq/system-design-101](https://github.com/ByteByteGoHq/system-design-101) | 91,237 | — | Explain complex systems using visuals and simple terms. Help you prepare for system design interviews. | W |
| [awesomedata/awesome-public-datasets](https://github.com/awesomedata/awesome-public-datasets) | 80,172 | — | A topic-centric list of HQ open datasets. | W |
| [openai/openai-cookbook](https://github.com/openai/openai-cookbook) | 77,199 | Jupyter Notebook | Examples and guides for using the OpenAI API | A·W |
| [sdmg15/Best-websites-a-programmer-should-visit](https://github.com/sdmg15/Best-websites-a-programmer-should-visit) | 76,153 | — | :link: Some useful websites for programmers. | W |
| [binhnguyennus/awesome-scalability](https://github.com/binhnguyennus/awesome-scalability) | 75,806 | — | The Patterns of Scalable, Reliable, and Performant Large-Scale Systems | W |
| [josephmisiti/awesome-machine-learning](https://github.com/josephmisiti/awesome-machine-learning) | 74,842 | Python | A curated list of awesome Machine Learning frameworks, libraries and software. | W |
| [prakhar1989/awesome-courses](https://github.com/prakhar1989/awesome-courses) | 72,933 | — | :books: List of awesome university courses for learning Computer Science! | W |
| [rust-unofficial/awesome-rust](https://github.com/rust-unofficial/awesome-rust) | 60,591 | Rust | A curated list of Rust code and resources. | W |
| [ultralytics/yolov5](https://github.com/ultralytics/yolov5) | 58,280 | Python | Ultralytics YOLOv5 in PyTorch for object detection, instance segmentation, classification, training, and expor… | W |
| [deepfakes/faceswap](https://github.com/deepfakes/faceswap) | 57,607 | Python | Deepfakes Software For All | W |
| [poteto/hiring-without-whiteboards](https://github.com/poteto/hiring-without-whiteboards) | 53,311 | JavaScript | ⭐️  Companies that don't have a broken hiring process | W |
| [charlax/professional-programming](https://github.com/charlax/professional-programming) | 51,679 | Python | A collection of learning resources for curious software engineers | W |
| [lukasz-madon/awesome-remote-job](https://github.com/lukasz-madon/awesome-remote-job) | 50,685 | — | A curated list of awesome remote jobs and resources. Inspired by https://github.com/vinta/awesome-python | W |
| [akullpp/awesome-java](https://github.com/akullpp/awesome-java) | 49,557 | — | A curated list of awesome frameworks, libraries and software for the Java programming language. | W |
| [SimplifyJobs/Summer2027-Internships](https://github.com/SimplifyJobs/Summer2027-Internships) | 48,428 | Python | Summer 2027 software engineering, data science, AI, quant, product management, and hardware internship posting… | W |
| [karanpratapsingh/system-design](https://github.com/karanpratapsingh/system-design) | 46,936 | — | Learn how to design systems at scale and prepare for system design interviews | W |
| [deepseek-ai/awesome-deepseek-integration](https://github.com/deepseek-ai/awesome-deepseek-integration) | 39,908 | — | Integrate the DeepSeek API into popular software | W |
| [openai/gym](https://github.com/openai/gym) | 37,239 | Python | A toolkit for developing and comparing reinforcement learning algorithms. | W |
| [satwikkansal/wtfpython](https://github.com/satwikkansal/wtfpython) | 37,145 | Python | What the f*ck Python? 😱 | W |
| [open-guides/og-aws](https://github.com/open-guides/og-aws) | 36,462 | Shell | 📙 Amazon Web Services — a practical guide | W |
| [kuchin/awesome-cto](https://github.com/kuchin/awesome-cto) | 35,762 | — | A curated and opinionated list of resources for Chief Technology Officers, with the emphasis on startups | A·W |
| [datawhalechina/easy-vibe](https://github.com/datawhalechina/easy-vibe) | 20,440 | JavaScript | 💻  Vibe Coding 101｜Your First Course For AI Product Builders. | A·W |
| [ZachGoldberg/Startup-CTO-Handbook](https://github.com/ZachGoldberg/Startup-CTO-Handbook) | 14,233 | — | The Startup CTO's Handbook, a book covering leadership, management and technical topics for leaders of softwar… | A·W |
| [parro-it/awesome-micro-npm-packages](https://github.com/parro-it/awesome-micro-npm-packages) | 4,624 | — | A curated list of small, focused npm packages. | A |
| [ProductHired/open-product-management](https://github.com/ProductHired/open-product-management) | 4,519 | — | A curated list of product management advice for technical people. | A |
| [FoundationAgents/awesome-foundation-agents](https://github.com/FoundationAgents/awesome-foundation-agents) | 2,232 | — | About Awesome things towards foundation agents. Papers / Repos / Blogs / ... | W |
| [domenicosolazzo/awesome-okr](https://github.com/domenicosolazzo/awesome-okr) | 1,817 | — | A curated list about OKR (Objective - Key Results) | A·W |
| [t-mart/kill-sticky](https://github.com/t-mart/kill-sticky) | 912 | JavaScript | Bookmarklet to remove sticky elements and restore scrolling to web pages! | W |
| [rwaldron/tc39-notes](https://github.com/rwaldron/tc39-notes) | 591 | JavaScript | TC39 Meeting Notes | A |
| [lilianweng/deep-reinforcement-learning-gym](https://github.com/lilianweng/deep-reinforcement-learning-gym) | 316 | Python | Deep reinforcement learning model implementation in Tensorflow + OpenAI gym | W |
| [BerkeleyTrue/warning](https://github.com/BerkeleyTrue/warning) | 221 | JavaScript | A mirror of Facebook's Warning | A |
| [roboco-io/awesome-vibecoding](https://github.com/roboco-io/awesome-vibecoding) | 217 | JavaScript | A curated list of resources, tutorials, best practices, and examples for Vibe Coding, the emerging paradigm of… | A·W |
| [wubin28/book-ai-programming-assistants-and-vibe-coding](https://github.com/wubin28/book-ai-programming-assistants-and-vibe-coding) | 5 | TypeScript | The book "AI Programming Assistants and Vibe Coding" Preview and Code 《AI编程助手：Vibe实战避坑记》试读与配套代码 | A·W |
| [NextFrontierBuilds/moltbot-best-practices](https://github.com/NextFrontierBuilds/moltbot-best-practices) | 0 | — | Best practices for AI agents (OpenClaw/Moltbot). Learn from real failures. Confirms before executing, shows dr… | A·W |
| [ShubhamKNIT/LLM_and_Agents](https://github.com/ShubhamKNIT/LLM_and_Agents) | 0 | Python | This repository for learning end-to-end LLM engineering fundamentals and also learn about building trending AI… | A·W |

### 📰 RSS / 信息获取（30 个）

| 仓库 | ⭐ | 语言 | 简介 | 出现于 |
|:---|---:|:---|:---|:---|
| [trimstray/the-book-of-secret-knowledge](https://github.com/trimstray/the-book-of-secret-knowledge) | 259,042 | — | A collection of inspiring lists, manuals, cheatsheets, blogs, hacks, one-liners, cli/web tools and more. | W |
| [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) | 108,521 | Jupyter Notebook | Implement a ChatGPT-like LLM in PyTorch from scratch, step by step | W |
| [karpathy/autoresearch](https://github.com/karpathy/autoresearch) | 100,143 | Python | AI agents running research on single-GPU nanochat training automatically | A·W·W |
| [labmlai/annotated_deep_learning_paper_implementations](https://github.com/labmlai/annotated_deep_learning_paper_implementations) | 67,758 | Python | 🧑‍🏫 60+ Implementations/tutorials of deep learning papers with side-by-side notes 📝; including transformers (o… | W |
| [jingyaogong/minimind](https://github.com/jingyaogong/minimind) | 65,577 | Python | 🧠 Train a 64M-parameter LLM from scratch in just 2h! | W |
| [tobi/qmd](https://github.com/tobi/qmd) | 31,173 | TypeScript | mini cli search engine for your docs, knowledge bases, meeting notes, whatever. Tracking current sota approach… | A |
| [pgvector/pgvector](https://github.com/pgvector/pgvector) | 23,698 | C | Open-source vector similarity search for Postgres | A·W |
| [joonspk-research/generative_agents](https://github.com/joonspk-research/generative_agents) | 22,388 | — | Generative Agents: Interactive Simulacra of Human Behavior | W |
| [antirez/kilo](https://github.com/antirez/kilo) | 9,240 | C | A text editor in less than 1000 LOC with syntax highlight and search. | W |
| [rasbt/reasoning-from-scratch](https://github.com/rasbt/reasoning-from-scratch) | 5,847 | Jupyter Notebook | Implement a reasoning LLM in PyTorch from scratch, step by step | W |
| [bikini/exploitarium](https://github.com/bikini/exploitarium) | 5,198 | Python | A single archive of public exploit PoCs and vulnerability research writeups. At the time I post these, none ha… | W |
| [karpathy/reader3](https://github.com/karpathy/reader3) | 3,908 | Python | Quick illustration of how one can easily read books together with LLMs. It's great and I highly recommend it. | W·W |
| [miolini/autoresearch-macos](https://github.com/miolini/autoresearch-macos) | 2,426 | Python | AI agents running research on single-GPU nanochat training automatically adopted for MacOS | A·W·W |
| [logchimp/logchimp](https://github.com/logchimp/logchimp) | 1,137 | TypeScript | 🔥 🔥 🔥 Open Source Canny, ProductBoard, UserJot Alternative. Track your customers feedback to build better prod… | A·W |
| [simonw/research](https://github.com/simonw/research) | 804 | Rust | Research projects | W·W |
| [WebReflection/url-search-params](https://github.com/WebReflection/url-search-params) | 760 | JavaScript | Simple polyfill for URLSearchParams standard | A |
| [jsegov/autoresearch-win-rtx](https://github.com/jsegov/autoresearch-win-rtx) | 754 | Python | AI agents running research on single-GPU nanochat training automatically | A·W·W |
| [smallnest/autoresearch](https://github.com/smallnest/autoresearch) | 578 | Shell | autodevelop： autoresearch for software development | A·W·W |
| [AdnaneKhan/Cacheract](https://github.com/AdnaneKhan/Cacheract) | 176 | TypeScript | GitHub Actions Cache Native Malware - for Educational and Research Purposes only. | W |
| [wangnengdejiamao/Astro_Agent](https://github.com/wangnengdejiamao/Astro_Agent) | 95 | Python | End-to-end astronomy research agent: a LangGraph state machine that resolves a target, fetches multi-survey da… | A·W |
| [OpenSPG/KAG-Thinker](https://github.com/OpenSPG/KAG-Thinker) | 92 | Python | An interactive thinking and deep reasoning model. It provides a cognitive reasoning paradigm for complex multi… | A·W·W |
| [andyluo7/autoresearch](https://github.com/andyluo7/autoresearch) | 81 | Python | AI agents running research on single-GPU nanochat training automatically | W |
| [antirez/simple-language-model](https://github.com/antirez/simple-language-model) | 73 | Python | Code for the video on feed-forward language model | W |
| [antirez/hnstyle](https://github.com/antirez/hnstyle) | 57 | Python | Code to reproduce the Hacker News users fingerprinting with Burrows method | W |
| [ljharb/side-channel](https://github.com/ljharb/side-channel) | 19 | JavaScript | Store information about any JS value in a side channel. Uses WeakMap if available. | A |
| [LostAbaddon/InfoCollector](https://github.com/LostAbaddon/InfoCollector) | 16 | — | 智能信息收集系统 - 自动从多个可靠信息源收集、分析和汇总信息 | A·W |
| [ljharb/side-channel-list](https://github.com/ljharb/side-channel-list) | 4 | JavaScript | Store information about any JS value in a side channel, using a linked list. | A |
| [ljharb/side-channel-map](https://github.com/ljharb/side-channel-map) | 2 | JavaScript | Store information about any JS value in a side channel, using a Map. | A |
| [ljharb/side-channel-weakmap](https://github.com/ljharb/side-channel-weakmap) | 2 | JavaScript | Store information about any JS value in a side channel, using a WeakMap for objects and a Map for primitives. | A |
| [bouzidkobchi/Software_Engineering_Trends_Agent](https://github.com/bouzidkobchi/Software_Engineering_Trends_Agent) | 0 | — | LLM powered search agent for Software Engineering Trends | A·W |

### 🧪 测试 / 评测 / 可观测（29 个）

| 仓库 | ⭐ | 语言 | 简介 | 出现于 |
|:---|---:|:---|:---|:---|
| [ohmyzsh/ohmyzsh](https://github.com/ohmyzsh/ohmyzsh) | 190,637 | Shell | 🙃   A delightful community-driven (with 2,500+ contributors) framework for managing your zsh configuration. In… | W |
| [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | 147,195 | Python | The most powerful and modular diffusion model GUI, api and backend with a graph/nodes interface. The fastest l… | W |
| [Hack-with-Github/Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking) | 125,765 | — | A collection of various awesome lists for hackers, pentesters and security researchers | W |
| [jaywcjlove/awesome-mac](https://github.com/jaywcjlove/awesome-mac) | 118,682 | Swift |  This project is dedicated to collecting high-quality macOS software and organizing them systematically by di… | W |
| [ruvnet/RuView](https://github.com/ruvnet/RuView) | 104,462 | Rust | π RuView turns commodity WiFi signals into real-time spatial intelligence, vital sign monitoring, and presence… | W |
| [sindresorhus/awesome-nodejs](https://github.com/sindresorhus/awesome-nodejs) | 67,534 | — | :zap: Delightful Node.js packages and resources [BECAUSE OF TOO MUCH SPAM AND LOW-QUALITY SUBMISSIONS, SUBMISS… | W |
| [karpathy/nanoGPT](https://github.com/karpathy/nanoGPT) | 64,835 | Python | The simplest, fastest repository for training/finetuning medium-sized GPTs. | A·W·W |
| [DefinitelyTyped/DefinitelyTyped](https://github.com/DefinitelyTyped/DefinitelyTyped) | 51,481 | TypeScript | The repository for high quality TypeScript type definitions. | A |
| [Unitech/pm2](https://github.com/Unitech/pm2) | 43,335 | JavaScript | Node.js/Typescript/Bun Production Process Manager with a built-in Load Balancer. | A |
| [standard/standard](https://github.com/standard/standard) | 29,426 | JavaScript | 🌟 JavaScript Style Guide, with linter & automatic code fixer | A |
| [websockets/ws](https://github.com/websockets/ws) | 22,830 | JavaScript | Simple to use, blazing fast and thoroughly tested WebSocket client and server for Node.js | A |
| [meta/flow](https://github.com/meta/flow) | 22,318 | Rust | Adds static typing to JavaScript to improve developer productivity and code quality. | A |
| [openai/evals](https://github.com/openai/evals) | 19,751 | Python | Evals is a framework for evaluating LLMs and LLM systems, and an open-source registry of benchmarks. | A·W |
| [mailhog/MailHog](https://github.com/mailhog/MailHog) | 16,209 | Go | Web and API based SMTP testing | W |
| [karma-runner/karma](https://github.com/karma-runner/karma) | 11,951 | JavaScript | Spectacular Test Runner for JavaScript | A |
| [OpenBMB/ToolBench](https://github.com/OpenBMB/ToolBench) | 5,772 | Python | [ICLR'24 spotlight] An open platform for training, serving, and evaluating large language model for tool learn… | A·W |
| [tc39/test262](https://github.com/tc39/test262) | 2,851 | JavaScript | Official ECMAScript Conformance Test Suite | W |
| [Doorman11991/smallcode](https://github.com/Doorman11991/smallcode) | 2,023 | JavaScript | AI coding agent optimized for small LLMs. 87% benchmark with 4B-active model. | A·W |
| [mysticatea/eslint-plugin-node](https://github.com/mysticatea/eslint-plugin-node) | 956 | JavaScript | Additional ESLint's rules for Node.js | A |
| [ColemanGariety/gulp-nodemon](https://github.com/ColemanGariety/gulp-nodemon) | 523 | JavaScript | gulp + nodemon + convenience | A |
| [scroll-into-view/compute-scroll-into-view](https://github.com/scroll-into-view/compute-scroll-into-view) | 331 | JavaScript | Utility for calculating what should be scrolled, how it's scrolled is up to you | A |
| [antirez/redis-tools](https://github.com/antirez/redis-tools) | 210 | C | Abandoned project "Redis tools". What was relevant is now part of redis-cli & redis-benchmark | W |
| [micromatch/to-regex-range](https://github.com/micromatch/to-regex-range) | 174 | JavaScript | Pass two numbers, get a regex-compatible source string for matching ranges. Fast compiler, optimized regex, an… | A |
| [update/update](https://github.com/update/update) | 135 | JavaScript | Update is a new developer framework and CLI for automating updates of any kind in code projects. If you know h… | A |
| [base-repos/base](https://github.com/base-repos/base) | 105 | JavaScript | Base is the foundation for creating modular, unit testable and highly pluggable, server-side node.js applicati… | A |
| [jonschlinkert/repeat-string](https://github.com/jonschlinkert/repeat-string) | 51 | JavaScript | Repeat the given string n times. Fastest implementation for repeating a string (2x faster than the native meth… | A |
| [Nipi64310/llmwiki-test](https://github.com/Nipi64310/llmwiki-test) | 37 | Python | 对 Karpathy 的 LLM Wiki 理念的一次完整实践测试——让 LLM Agent 自动构建和维护一个结构化、互相链接的 Markdown 知识库。 | W |
| [jonschlinkert/expand-range](https://github.com/jonschlinkert/expand-range) | 24 | JavaScript | Faster, bash-like range expansion. Expand a range of numbers or letters, uppercase or lowercase. See the bench… | A |
| [wenbo0527/wenbo0527](https://github.com/wenbo0527/wenbo0527) | 0 | — | AI+ 数据产品负责人 · 文博 · 个人主页（GitHub Profile README） |  |

### 📊 数据 / BI / 数仓（26 个）

| 仓库 | ⭐ | 语言 | 简介 | 出现于 |
|:---|---:|:---|:---|:---|
| [bregman-arie/devops-exercises](https://github.com/bregman-arie/devops-exercises) | 86,869 | Python | Linux, Jenkins, AWS, SRE, Prometheus, Docker, Python, Ansible, Git, Kubernetes, Terraform, OpenStack, SQL, NoS… | W |
| [Asabeneh/30-Days-Of-Python](https://github.com/Asabeneh/30-Days-Of-Python) | 78,945 | Python | The 30 Days of Python programming challenge is a step-by-step guide to learn the Python programming language i… | W |
| [redis/redis](https://github.com/redis/redis) | 77,512 | C | For developers, who are building real-time data-driven applications, Redis is the preferred, fastest, and most… | W·W |
| [makeplane/plane](https://github.com/makeplane/plane) | 62,538 | TypeScript | 🔥🔥🔥 Open-source Jira, Linear, Monday, and ClickUp alternative. Plane is a modern project management platform t… | A·W·W |
| [calcom/cal.diy](https://github.com/calcom/cal.diy) | 50,104 | TypeScript | Scheduling infrastructure for absolutely everyone. | W |
| [The-Vibe-Company/quivr](https://github.com/The-Vibe-Company/quivr) | 39,657 | Go | An open-source engine that turns continuous content streams into search and monitoring. Durable ingestion, hyb… | W |
| [airbytehq/airbyte](https://github.com/airbytehq/airbyte) | 22,399 | Python | Open-source data movement for ELT pipelines and AI agents — from APIs, databases & files to warehouses, lakes,… | A·W |
| [confident-ai/deepeval](https://github.com/confident-ai/deepeval) | 19,516 | Python | The LLM Evaluation Framework | A·W |
| [apache/doris](https://github.com/apache/doris) | 16,227 | Java | Apache Doris is a real-time analytics and hybrid search database for AI agents. | A·W·W |
| [dbt-labs/dbt](https://github.com/dbt-labs/dbt) | 14,175 | Rust | dbt enables data analysts and engineers to transform their data using the same practices that software enginee… | A·W |
| [sqlalchemy/sqlalchemy](https://github.com/sqlalchemy/sqlalchemy) | 12,288 | Python | The Database Toolkit for Python | A·W |
| [Leantime/leantime](https://github.com/Leantime/leantime) | 12,115 | PHP | Leantime is a goals focused project management system for non-project managers. Building with ADHD, Autism, an… | A·W |
| [simonw/datasette](https://github.com/simonw/datasette) | 11,588 | Python | An open source multi-tool for exploring and publishing data | W |
| [sqlite/sqlite](https://github.com/sqlite/sqlite) | 11,030 | C | Official Git mirror of the SQLite source tree | W |
| [apache/gravitino](https://github.com/apache/gravitino) | 3,374 | Java | World's most powerful open data catalog for building a high-performance, geo-distributed and federated metadat… | A·W·W |
| [microsoft/pg_durable](https://github.com/microsoft/pg_durable) | 2,851 | Rust | PostgreSQL in-database durable execution | W |
| [simonw/sqlite-utils](https://github.com/simonw/sqlite-utils) | 2,199 | Python | Python CLI utility and library for manipulating SQLite databases | W |
| [HKUSTDial/NL2SQL_Handbook](https://github.com/HKUSTDial/NL2SQL_Handbook) | 1,634 | Python | This is a continuously updated handbook for readers to easily track the latest Text-to-SQL techniques in the l… | A·W |
| [RamiAwar/dataline](https://github.com/RamiAwar/dataline) | 1,596 | TypeScript | Chat with your data - AI data analysis and visualization on CSV, Postgres, MySQL, Snowflake, SQLite... | A·W |
| [micromatch/picomatch](https://github.com/micromatch/picomatch) | 1,316 | JavaScript | Blazing fast and accurate glob matcher written JavaScript, with no dependencies and full support for standard … | A |
| [Canner/wren-engine](https://github.com/Canner/wren-engine) | 662 | Java | This repository has been merged into Canner/WrenAI under the core/ directory | A·W |
| [HKUSTDial/NL2SQL360](https://github.com/HKUSTDial/NL2SQL360) | 141 | Python | 🔥[VLDB'24] Official repository for the paper “The Dawn of Natural Language to SQL: Are We Fully Ready?” | A·W |
| [bigbigwatermalon/FinSQL](https://github.com/bigbigwatermalon/FinSQL) | 47 | Python |  | A·W |
| [trieu/leo-cdp-framework](https://github.com/trieu/leo-cdp-framework) | 16 | Java | LEO CDP is an open-source, AI-first Customer Data Platform for building customizable, self-hosted, privacy-fri… | A·W |
| [simonw/datasette-explain](https://github.com/simonw/datasette-explain) | 12 | Python | Explain and validate SQL queries as you type them into Datasette | W |
| [danielguidid/delivery-industry-growth-analytics](https://github.com/danielguidid/delivery-industry-growth-analytics) | 1 | Jupyter Notebook | End-to-end data analysis case study in the on-demand delivery industry. Using a fictitious company (OnTime), t… | A·W |

### 🤖 模型 / 推理 / 训练（26 个）

| 仓库 | ⭐ | 语言 | 简介 | 出现于 |
|:---|---:|:---|:---|:---|
| [ollama/ollama](https://github.com/ollama/ollama) | 187,276 | Go | Get up and running with Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, Gemma and other models. | W |
| [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | 135,373 | C++ | LLM inference in C/C++ | A·W·W |
| [unslothai/unsloth](https://github.com/unslothai/unsloth) | 79,625 | Python | Local UI to run and train LLMs and diffusion models. Supports GGUF, MLX, Qwen3.8, DeepSeek-V4.1, MiniMax-H3, G… | W |
| [nomic-ai/gpt4all](https://github.com/nomic-ai/gpt4all) | 77,344 | C++ | GPT4All: Run Local LLMs on Any Device. Open-source and available for commercial use. | W |
| [hiyouga/LlamaFactory](https://github.com/hiyouga/LlamaFactory) | 76,071 | Python | Unified Efficient Fine-Tuning of 100+ LLMs & VLMs (ACL 2024) | W |
| [xtekky/gpt4free](https://github.com/xtekky/gpt4free) | 67,078 | Python | The official gpt4free repository \| various collection of powerful language models \| opus 4.6 gpt 5.3 kimi 2.… | W |
| [karpathy/nanochat](https://github.com/karpathy/nanochat) | 60,610 | Python | The best ChatGPT that $100 can buy. | A·W·W |
| [meta-llama/llama](https://github.com/meta-llama/llama) | 59,631 | Python | Inference code for Llama models | W |
| [oobabooga/textgen](https://github.com/oobabooga/textgen) | 47,737 | Python | Open-source desktop app for local LLMs. Text, vision, tool-calling, OpenAI/Anthropic-compatible API. 100% priv… | W |
| [karpathy/llm.c](https://github.com/karpathy/llm.c) | 31,493 | Cuda | LLM training in simple, raw C/CUDA | A·W·W |
| [ai/nanoid](https://github.com/ai/nanoid) | 27,133 | JavaScript | A tiny (118 bytes), secure, URL-friendly, unique string ID generator for JavaScript | A |
| [karpathy/llm-council](https://github.com/karpathy/llm-council) | 26,641 | Python | LLM Council works together to answer your hardest questions | W·W |
| [antirez/ds4](https://github.com/antirez/ds4) | 24,379 | C | DeepSeek 4 Flash and PRO local inference engine for Metal, CUDA and ROCm | A·W |
| [karpathy/llama2.c](https://github.com/karpathy/llama2.c) | 20,281 | C | Inference Llama 2 in one file of pure C | W·W |
| [opencode-ai/opencode](https://github.com/opencode-ai/opencode) | 13,911 | Go | A powerful AI coding agent. Built for the terminal. | A |
| [simonw/llm](https://github.com/simonw/llm) | 12,768 | Python | Access large language models from the command-line | W |
| [karpathy/build-nanogpt](https://github.com/karpathy/build-nanogpt) | 5,646 | Python | Video+code lecture on building nanoGPT from scratch | W·W |
| [karpathy/rendergit](https://github.com/karpathy/rendergit) | 2,507 | Python | Render any git repo into a single static HTML page for humans or LLMs | W·W |
| [simonw/tools](https://github.com/simonw/tools) | 1,933 | HTML | Assorted useful tools, almost entirely generated using LLMs | W |
| [jmaczan/tiny-vllm](https://github.com/jmaczan/tiny-vllm) | 1,195 | C++ | Build your own high performance LLM inference engine in C++ and CUDA - a smaller version of vLLM | W |
| [lilianweng/transformer-tensorflow](https://github.com/lilianweng/transformer-tensorflow) | 485 | Python | Implementation of Transformer Model in Tensorflow | W |
| [simonw/llm-gemini](https://github.com/simonw/llm-gemini) | 466 | Python | LLM plugin to access Google's Gemini family of models | W |
| [simonw/llm-openrouter](https://github.com/simonw/llm-openrouter) | 389 | Python | LLM plugin for models hosted by OpenRouter | W |
| [simonw/llm-anthropic](https://github.com/simonw/llm-anthropic) | 253 | Python | LLM access to models by Anthropic, including the Claude series | W |
| [simonw/llm-keys-ui](https://github.com/simonw/llm-keys-ui) | 13 | Python | LLM web UI for setting keys | W |
| [XuHuangbiao/LIMSSR](https://github.com/XuHuangbiao/LIMSSR) | 11 | Python | [ICML'26 Spotlight] Code for ''LIMSSR: LLM-Driven Sequence-to-Score Reasoning under Training-Time Incomplete M… | W·W |

### 🛠 DevOps / 基础设施（21 个）

| 仓库 | ⭐ | 语言 | 简介 | 出现于 |
|:---|---:|:---|:---|:---|
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | 210,677 | TypeScript | Fair-code workflow automation platform with native AI capabilities. Combine visual building with custom code, … | W |
| [ripienaar/free-for-dev](https://github.com/ripienaar/free-for-dev) | 143,005 | HTML | A list of SaaS, PaaS and IaaS offerings that have free tiers of interest to devops and infradev | W |
| [odysseus-dev/odysseus](https://github.com/odysseus-dev/odysseus) | 95,730 | Python | Self-hosted AI workspace. | W |
| [gin-gonic/gin](https://github.com/gin-gonic/gin) | 89,529 | Go | Gin is a high-performance HTTP web framework written in Go. It provides a Martini-like API but with significan… | W |
| [expressjs/express](https://github.com/expressjs/express) | 69,656 | JavaScript | Fast, unopinionated, minimalist web framework for node. | A |
| [AstrBotDevs/AstrBot](https://github.com/AstrBotDevs/AstrBot) | 47,056 | Python | AI Agent Assistant & development framework that integrates lots of IM platforms, LLMs, plugins and AI feature,… | W |
| [awesome-foss/awesome-sysadmin](https://github.com/awesome-foss/awesome-sysadmin) | 35,731 | — | A curated list of amazingly awesome open-source sysadmin resources. | W |
| [remy/nodemon](https://github.com/remy/nodemon) | 26,664 | JavaScript | Monitor for any changes in your node.js application and automatically restart the server - perfect for develop… | A |
| [plankanban/planka](https://github.com/plankanban/planka) | 12,688 | JavaScript | Elegant open source project tracking. Self-hosted Kanban for teams — free Community edition, with PLANKA Pro f… | A·W |
| [kanboard/kanboard](https://github.com/kanboard/kanboard) | 9,961 | PHP | Kanban project management software | A·W |
| [senchalabs/connect](https://github.com/senchalabs/connect) | 9,865 | JavaScript | Connect is an extensible HTTP server framework for node using "plugins" known as middleware. | A |
| [brunch/brunch](https://github.com/brunch/brunch) | 6,754 | JavaScript | 🍴 Web applications made easy. Since 2011. | A |
| [prometheus/blackbox_exporter](https://github.com/prometheus/blackbox_exporter) | 5,946 | Go | Blackbox prober exporter | W |
| [python-lsp/python-lsp-server](https://github.com/python-lsp/python-lsp-server) | 2,607 | Python | Fork of the python-language-server project, maintained by the Spyder IDE team and the community | W |
| [form-data/form-data](https://github.com/form-data/form-data) | 2,361 | JavaScript | A module to create readable `"multipart/form-data"` streams.  Can be used to submit forms and file uploads to … | A |
| [apache/atlas](https://github.com/apache/atlas) | 2,163 | Java | Apache Atlas - Open Metadata Management and Governance capabilities across the Hadoop platform and beyond | A·W |
| [StartupHakk/OpenMonoAgent.ai](https://github.com/StartupHakk/OpenMonoAgent.ai) | 1,919 | C# | (BETA) AI shouldn't have a meter. Unlimited tokens. Forever. Your machine. Your agent. Use it from anywhere. T… | A·W |
| [jshttp/cookie](https://github.com/jshttp/cookie) | 1,539 | TypeScript | HTTP server cookie parsing and serialization | A |
| [pillarjs/send](https://github.com/pillarjs/send) | 814 | JavaScript | Streaming static file server with Range and conditional-GET support | A |
| [StoneT2000/lerobot-sim2real](https://github.com/StoneT2000/lerobot-sim2real) | 418 | Python | LeRobot sim2real code. Train in fast simulation and deploy visual policies zero shot to the real world | W |
| [geerlingguy/ansible-role-mailhog](https://github.com/geerlingguy/ansible-role-mailhog) | 66 | Shell | Ansible Role - MailHog for catching and viewing emails | W |

### 🔐 安全 / 隐私 / 逆向（16 个）

| 仓库 | ⭐ | 语言 | 简介 | 出现于 |
|:---|---:|:---|:---|:---|
| [awesome-selfhosted/awesome-selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) | 337,756 | — | A list of Free Software network services and web applications which can be hosted on your own servers | W |
| [fatedier/frp](https://github.com/fatedier/frp) | 110,605 | Go | A fast reverse proxy to help you expose a local server behind a NAT or firewall to the internet. | W |
| [openbq-org/OpenBB](https://github.com/openbq-org/OpenBB) | 75,475 | Python | Open Data Platform for analysts, quants and AI agents. | W |
| [freqtrade/freqtrade](https://github.com/freqtrade/freqtrade) | 56,959 | Python | Free, open source crypto trading bot | W |
| [librepods-org/librepods](https://github.com/librepods-org/librepods) | 30,769 | Kotlin | AirPods liberated from Apple's ecosystem. | W |
| [TecharoHQ/anubis](https://github.com/TecharoHQ/anubis) | 24,208 | Go | Weighs the soul of incoming HTTP requests to stop AI crawlers | W·W |
| [motdotla/dotenv](https://github.com/motdotla/dotenv) | 20,567 | JavaScript | Loads environment variables from .env for nodejs projects. | A |
| [zedeus/nitter](https://github.com/zedeus/nitter) | 14,452 | Nim | Alternative Twitter front-end | W |
| [http-party/node-http-proxy](https://github.com/http-party/node-http-proxy) | 14,118 | JavaScript | A full-featured http proxy for node.js |  |
| [dotenvx/dotenvx](https://github.com/dotenvx/dotenvx) | 5,880 | JavaScript | a secure dotenv—from the creator of `dotenv` | A |
| [scrapinghub/dateparser](https://github.com/scrapinghub/dateparser) | 2,868 | Python | python parser for human readable dates | A·W |
| [RedisLabs/redis-cluster-proxy](https://github.com/RedisLabs/redis-cluster-proxy) | 1,053 | C | A proxy for Redis clusters. | W |
| [nodejs/security-wg](https://github.com/nodejs/security-wg) | 550 | Go | Node.js Ecosystem Security Working Group | A |
| [privacycg/CHIPS](https://github.com/privacycg/CHIPS) | 196 | Makefile | A proposal for a cookie attribute to partition cross-site cookies by top-level site | A |
| [jshttp/proxy-addr](https://github.com/jshttp/proxy-addr) | 143 | JavaScript | Determine address of proxied request | A |
| [simonw/datasette-auth-tokens](https://github.com/simonw/datasette-auth-tokens) | 15 | Python | Datasette plugin for authenticating access using API tokens | W |

---

## 三、需要留意的问题

### 3.1 已改名 / 转移的仓库（引用名失效）

| 原始引用 | 现名 | ⭐ |
|:---|:---|---:|
| kamranahmedse/developer-roadmap | [nilbuild/developer-roadmap](https://github.com/nilbuild/developer-roadmap) | 372,175 |
| affaan-m/everything-claude-code | [affaan-m/ECC](https://github.com/affaan-m/ECC) | 304,684 |
| facebook/react | [react/react](https://github.com/react/react) | 252,708 |
| forrestchang/andrej-karpathy-skills | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | 233,754 |
| Significant-Gravitas/Auto-GPT | [Significant-Gravitas/AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) | 188,065 |
| safishamsi/graphify | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | 149,076 |
| facebook/react-native | [react/react-native](https://github.com/react/react-native) | 126,941 |
| facebook/create-react-app | [react/create-react-app](https://github.com/react/create-react-app) | 103,230 |
| pewdiepie-archdaemon/odysseus | [odysseus-dev/odysseus](https://github.com/odysseus-dev/odysseus) | 95,730 |
| OpenBB-finance/OpenBB | [openbq-org/OpenBB](https://github.com/openbq-org/OpenBB) | 75,475 |
| openinterpreter/open-interpreter | [openinterpreter/openinterpreter](https://github.com/openinterpreter/openinterpreter) | 68,896 |
| pathwaycom/llm-app | [pathwaycom/serviette](https://github.com/pathwaycom/serviette) | 58,708 |
| SimplifyJobs/Summer2026-Internships | [SimplifyJobs/Summer2027-Internships](https://github.com/SimplifyJobs/Summer2027-Internships) | 48,428 |
| Unitech/PM2 | [Unitech/pm2](https://github.com/Unitech/pm2) | 43,335 |
| QuivrHQ/quivr | [The-Vibe-Company/quivr](https://github.com/The-Vibe-Company/quivr) | 39,657 |
| chat2db/Chat2DB | [OtterMind/Chat2DB](https://github.com/OtterMind/Chat2DB) | 28,364 |
| facebook/flow | [meta/flow](https://github.com/meta/flow) | 22,318 |
| steveyegge/gastown | [gastownhall/gastown](https://github.com/gastownhall/gastown) | 18,816 |
| explodinggradients/ragas | [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) | 16,343 |
| substack/node-browserify | [browserify/browserify](https://github.com/browserify/browserify) | 14,690 |
| ai/browserslist | [browserslist/browserslist](https://github.com/browserslist/browserslist) | 13,588 |
| nexu-io/html-anything | [nexu-io/openmotion](https://github.com/nexu-io/openmotion) | 10,072 |
| 1weiho/open-slide | [open-slide/open-slide](https://github.com/open-slide/open-slide) | 9,789 |
| bitinn/node-fetch | [node-fetch/node-fetch](https://github.com/node-fetch/node-fetch) | 8,846 |
| jakearchibald/es6-promise | [stefanpenner/es6-promise](https://github.com/stefanpenner/es6-promise) | 7,246 |
| radix-vue/radix-vue | [unovue/reka-ui](https://github.com/unovue/reka-ui) | 6,961 |
| node-serialport/node-serialport | [serialport/node-serialport](https://github.com/serialport/node-serialport) | 5,996 |
| workweave/router | [weave-os/router](https://github.com/weave-os/router) | 5,625 |
| facebook/prop-types | [meta/prop-types](https://github.com/meta/prop-types) | 4,443 |
| nvidia/skills | [NVIDIA/skills](https://github.com/NVIDIA/skills) | 4,021 |
| ashtuchkin/iconv-lite | [pillarjs/iconv-lite](https://github.com/pillarjs/iconv-lite) | 3,186 |
| jonschlinkert/micromatch | [micromatch/micromatch](https://github.com/micromatch/micromatch) | 3,046 |
| broofa/node-mime | [broofa/mime](https://github.com/broofa/mime) | 2,359 |
| domenic/proposal-dynamic-import | [tc39/proposal-dynamic-import](https://github.com/tc39/proposal-dynamic-import) | 1,867 |
| thysultan/stylis.js | [thysultan/stylis](https://github.com/thysultan/stylis) | 1,768 |
| css-modules/postcss-modules | [madyankin/postcss-modules](https://github.com/madyankin/postcss-modules) | 1,624 |
| sebmarkbage/ecmascript-rest-spread | [tc39/proposal-object-rest-spread](https://github.com/tc39/proposal-object-rest-spread) | 1,484 |
| Microsoft/tslib | [microsoft/tslib](https://github.com/microsoft/tslib) | 1,348 |
| feross/bittorrent-dht | [webtorrent/bittorrent-dht](https://github.com/webtorrent/bittorrent-dht) | 1,281 |
| motdotla/dotenv-expand | [dotenvx/dotenv-expand](https://github.com/dotenvx/dotenv-expand) | 1,057 |
| yyx990803/launch-editor | [vitejs/launch-editor](https://github.com/vitejs/launch-editor) | 724 |
| maxogden/websocket-stream | [max-mapper/websocket-stream](https://github.com/max-mapper/websocket-stream) | 667 |
| ben-eb/caniuse-lite | [browserslist/caniuse-lite](https://github.com/browserslist/caniuse-lite) | 617 |
| joi-lab/claudex | [razzant/claudexor](https://github.com/razzant/claudexor) | 525 |
| JacksonGariety/gulp-nodemon | [ColemanGariety/gulp-nodemon](https://github.com/ColemanGariety/gulp-nodemon) | 523 |
| Dokhacgiakhoa/google-antigravity | [Dokhacgiakhoa/Agent-Skills-4-Vibe-Coding-CLI](https://github.com/Dokhacgiakhoa/Agent-Skills-4-Vibe-Coding-CLI) | 515 |
| visionmedia/node-querystring | [tj/node-querystring](https://github.com/tj/node-querystring) | 455 |
| ismay/stylelint-no-unsupported-browser-features | [RJWadley/stylelint-no-unsupported-browser-features](https://github.com/RJWadley/stylelint-no-unsupported-browser-features) | 454 |
| visionmedia/haml.js | [tj/haml.js](https://github.com/tj/haml.js) | 409 |
| es128/anymatch | [micromatch/anymatch](https://github.com/micromatch/anymatch) | 402 |
| isaacs/node-which | [npm/node-which](https://github.com/npm/node-which) | 354 |
| freeformsystems/async-validate | [tmpfs-archive/async-validate](https://github.com/tmpfs-archive/async-validate) | 314 |
| expressjs/accepts | [jshttp/accepts](https://github.com/jshttp/accepts) | 266 |
| expressjs/type-is | [jshttp/type-is](https://github.com/jshttp/type-is) | 232 |
| antirez/resp3 | [antirez/RESP3](https://github.com/antirez/RESP3) | 229 |
| adnanekhan/cacheract | [AdnaneKhan/Cacheract](https://github.com/AdnaneKhan/Cacheract) | 176 |
| jonschlinkert/to-regex-range | [micromatch/to-regex-range](https://github.com/micromatch/to-regex-range) | 174 |
| TrySound/postcss-value-parser | [postcss/postcss-value-parser](https://github.com/postcss/postcss-value-parser) | 147 |
| antirez/redis-hashes | [redis/redis-hashes](https://github.com/redis/redis-hashes) | 105 |
| node-base/base | [base-repos/base](https://github.com/base-repos/base) | 105 |
| jonschlinkert/is-glob | [micromatch/is-glob](https://github.com/micromatch/is-glob) | 96 |
| rich-harris/sourcemap-codec | [Rich-Harris/sourcemap-codec](https://github.com/Rich-Harris/sourcemap-codec) | 69 |
| dimka665/range-regex | [voronind/range-regex](https://github.com/voronind/range-regex) | 45 |
| kitephp/soul-agent | [DiveWind/soul-agent](https://github.com/DiveWind/soul-agent) | 36 |
| jonschlinkert/expand-brackets | [micromatch/expand-brackets](https://github.com/micromatch/expand-brackets) | 27 |
| jonschlinkert/is-extglob | [micromatch/is-extglob](https://github.com/micromatch/is-extglob) | 24 |
| jonschlinkert/is-valid-glob | [micromatch/is-valid-glob](https://github.com/micromatch/is-valid-glob) | 24 |
| WebReflection/get-own-property-symbols | [es-shims/get-own-property-symbols](https://github.com/es-shims/get-own-property-symbols) | 23 |
| jonschlinkert/has-glob | [micromatch/has-glob](https://github.com/micromatch/has-glob) | 9 |
| jonschlinkert/expand-braces | [micromatch/expand-braces](https://github.com/micromatch/expand-braces) | 8 |
| ljharb/es-object-atoms | [es-shims/es-object-atoms](https://github.com/es-shims/es-object-atoms) | 6 |
| NeakHuang/openspec-omc-integration-team | [NeakHuang/OpenSpec-OMC-Integration-Team](https://github.com/NeakHuang/OpenSpec-OMC-Integration-Team) | 1 |

> 这些仓库的旧链接在知识库里仍然指向原名，**GitHub 会自动重定向**，但建议在 Wiki 中更新为现名。

### 3.2 无法解析的引用（68 条，逐条已定性）

#### (a) 已确认改名 —— 知识库需更新为新地址

| 原引用（已失效）| 现名 | ⭐ | 说明 |
|:---|:---|---:|:---|
| `Kimani54/superpowers` | [obra/superpowers](https://github.com/obra/superpowers) | 318,719 | 原 Kimani54/superpowers → obra/superpowers |
| `bytedance/DeerFlow` | [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | 85,409 | 大小写/命名规范化 |
| `karpathy/microgpt` | [karpathy/nanochat](https://github.com/karpathy/nanochat) | 60,610 | 作者重命名为 nanochat |
| `SalhaNabil/CloakBrowser` | [CloakHQ/CloakBrowser](https://github.com/CloakHQ/CloakBrowser) | 32,930 | 作者换组织 |
| `zeit/docs` | [github/docs](https://github.com/github/docs) | 21,474 | zeit → github |
| `apache/incubator-datafusion` | [apache/datafusion](https://github.com/apache/datafusion) | 9,601 | 出 Apache Incubator 孵化器 |
| `dateparser/dateparser` | [scrapinghub/dateparser](https://github.com/scrapinghub/dateparser) | 2,868 | 转入 scrapinghub |
| `salesforce/webarena` | [web-arena-x/webarena](https://github.com/web-arena-x/webarena) | 1,645 | 转入 web-arena-x 组织 |
| `alexanderhilaya/CIK-Bench` | [UCSC-VLAA/CIK-Bench](https://github.com/UCSC-VLAA/CIK-Bench) | 62 | 转入 UCSC-VLAA |
| `nicholasgao/history-footnote-engine` | [wenbo0527/history-footnote-engine](https://github.com/wenbo0527/history-footnote-engine) | 2 | 自有库迁至本人账号 |
| `wenbo0527/fintech-data-platform` | [wenbo0527/fintech-data-portal](https://github.com/wenbo0527/fintech-data-portal) | 1 | 自有库改名 |
| `wenbo0527/personal-site` | [wenbo0527/wenbo0527](https://github.com/wenbo0527/wenbo0527) | 0 | 自有库改名（Profile README） |

> 这 12 条在知识库里指向的旧地址已 404，**建议批量替换为现名**（脚本可一键改）。

#### (b) 仓库已删除或私有 —— 引用作废

| 引用 | 判定 |
|:---|:---|
| `axios/axios-migration-codemod` | 仓库已删除 |
| `axios/eslint-plugin-axios` | 仓库已删除 |
| `dominikg/tsconfck` | 仓库已删除 |
| `expo/expo-docs` | 仓库已删除 |
| `insidegui/TwoMillionKit` | 仓库已删除 |
| `jshttp/stream-utils` | 仓库已删除 |
| `jon-the-dev/github-ai-autobot-action` | 仓库已删除 |
| `nex-agi/Nex-N2` | 仓库已删除 |
| `redwanshahriarshubho/turings-light` | 仓库已删除 |
| `simonw-private/monthly` | 仓库已删除 |
| `substack/node-commondir` | 仓库已删除 |
| `substack/stream-handbook` | 仓库已删除 |
| `awesome-deerflow/awesome-deerflow` | 仓库已删除 |
| `happydog-intj/awesome-chinese-ai-agents` | 仓库已删除 |
| `wenbo0527/fintech-attribution-dashboard` | 自有库 · 私有或已删 |
| `wenbo0527/fintech-cdp-analytics` | 自有库 · 私有或已删 |

#### (c) URL 路径误匹配 —— **非仓库引用**，扫描时已剔除

- 占位/路径片段（`owner/repo`、`sponsors/xxx`、`topics/xxx` 等）：**23** 条
- commit SHA 片段（如 `simonw/36f567d1b3f8...`）：**17** 条
- 合计剔除 **40** 条，不计入有效仓库数

---

## 四、使用说明

- 本清单为**只读盘点**，未对知识库做任何写入/改写。
- `star` / `语言` / `归档状态` 为 **2026-11-17 10:03 实测值**（GitHub GraphQL API）。
- 「出现于」列：`W`=Wiki、`A`=05_AgentOutput、`K`=Workspace（Nick 工作区）。
- 机读版：`github_repos_inventory_20261117.csv`（同目录，UTF-8 BOM，Excel 可直开）。

---

*尼克·弗瑞 · 2026-11-17 CST*

---

## 五、口径更正说明（2026-11-17 11:10 CST）

本报告初版（10:03）未区分"全量 grep 命中"与"策展内容引用"，导致两个结论不可靠，**现更正**：

| # | 初版表述 | 更正后 | 依据 |
|:---:|:---|:---|:---|
| 1 | 「`langchain-ai/langgraph` 等 17 个仓库单点引用 121–124 次，是你的依赖清单，散落在 100+ 个文件里，没有统一台账」 | **错** —— 124 来自 124 个自动生成的每日追踪报告，**策展层仅 2 次**。真实依赖是**分散的低频引用**（151 仓库 / 253 次） | L-72.1 · L-72.2 |
| 2 | 「值得建 Agent 依赖台账，因为引用极度集中」 | **理由需修正** —— 台账的价值不是"集中"，而是**发现失效链接 + 追踪版本/改名**（本次已实测 12 条死链） | L-72 |

**不受影响的结论**（已复核仍成立）：
- 874 个 canonical 仓库、987 原始引用、主题分布、stars 分布、72 条改名、68 条无法解析定性
- 「Agent 类 218 vs 数仓/BI 类 26」的结构失衡 —— **该结论基于策展层与全量层共同成立**，仍有效

**关联**：`lesson-2026-11-17-gh-discover-noise-and-counting-caliber.md`（L-72）

---

*尼克·弗瑞 · 2026-11-17 11:10 CST · 口径更正*
