# Cordis 框架深度解析：从 QQ 机器人内核到 DeepSeek Harness 心脏

> 来源: Get 笔记
> 知识库: ai-practice (AI实践日志)
> KB 等级: ⭐self
> KB ID: K0BVyZM0
> 原始 ID: 1920418478783880288
> 创建时间: 2026-09-04 21:38:02
> 同步时间: 2026-09-06T06:00:43.983948

### 🏗️ 插件系统为什么需要专门的框架？

模块化只解决代码组织，**安装、配置、卸载、协作**四大问题需要插件系统回答。
- **四大痛点**：新功能接入、多环境配置、资源清理泄漏、依赖不稳定
- **Cordis 核心特点**：把「卸载」和「协作」从插件作者自觉 → **框架级保证**

### 👤 Cordis 是谁做的，出身如何？

由开发者 **Shigma（梦梦）** 一人主导的完整技术栈，最初服务于 Koishi 聊天机器人。
- **作者背景**：GitHub 130+ 公开仓库，2023 年底接受专访时为研二学生，做 QQ 机器人开发 5 年
- **技术栈家族**：
  - `koishi` = 跨平台聊天机器人框架
  - `cordis` = 插件化应用框架（核心骨架）
  - `@satorijs/core` = 跨平台聊天协议适配层
  - `schemastery` = 类型驱动 schema 校验器
  - `minato` = 类型驱动数据库框架
  - `cosmokit` = 通用工具集
- **发展时间线**：
  - 2020 年 1 月：Koishi 首个正式版本发布
  - 2022 年 4 月：`cordis` 包登上 npm
  - 2023 年底：进入 3.x 版本
  - 2024 年 11 月：Cordis 4.0 预发布，**基于 fiber 的生命周期体系**彻底重构
- **名字含义**：拉丁语「心（cor）」的所有格，意为**心脏**
- **论文配套**：《A Programming Paradigm for Spatiotemporal Composability》88 页预印本，署名单位北京大学与 DeepSeek-AI，第一作者 Yifan Shi

### 🎯 Cordis 的定位是什么，和 DI 容器有啥不一样？

它是**元框架（meta-framework）**，回答「谁在什么时候活着」，不预设业务领域。
- **传统 DI 容器**：回答「谁创建谁」，假设服务一旦绑定就永久存在
- **Cordis**：回答「谁在什么时候活着」，假设**服务可以随时出现也可以随时消失**
- **适用场景**：QQ 机器人、Agent 运行时等需要动态组合的系统

### 🧩 Cordis 的五个核心概念是什么？

全部语义浓缩为 **插件、上下文、注入、事件、可逆副作用** 五个概念。

#### 第一个概念：插件有哪几种形态？

共三种形态，**插件只描述贡献，应用长什么样由配置决定**。
- **函数形态**：最常见，`export function apply(ctx: Context) {}`
- **对象形态**：带 name 属性的对象，包含 apply 方法
- **类形态**：继承 Service，对外提供服务时使用
- **配置即组合**：`cordis.yml` 配置文件直接定义插件树，无需框架启动代码

#### 第二个概念：上下文（Context）是干什么的？

`ctx` 是一切操作的入口，**插件树呈层级结构，卸载按层级递归**。
- **核心能力**：监听事件、注册副作用、挂载子插件、读取/提供服务
- **插件树结构**：
  - 子上下文继承父级所有可见性
  - 父插件卸载 → 所有子插件递归卸载
  - 子插件卸载 → 不影响兄弟和父级
- **DSH 对应**：每个功能（工具、模型、会话、面板）对应一次 `ctx.plugin()`

#### 第三个概念：fiber 怎么管理插件生命周期？

每个已加载插件实例对应一个 fiber 状态机，**无论因何卸载，清理都是自动的**。
- **状态流转**：
  - `PENDING`：已声明，依赖服务未就绪
  - `LOADING` / `ACTIVE`：apply 执行中 / 已完成
  - `FAILED`：apply 抛异常或配置校验失败
  - `UNLOADING` / `DISPOSED`：清理中 / 已拆除
- **卸载触发原因**：配置修改、热重载、显式 dispose、依赖服务消失
- **自动重载**：注入的服务恢复后，插件自动从 PENDING 重新加载
- **DSH 巡检**：`cordis_inspect` 工具检查每个 fiber 状态

#### 第四个概念：effect 可逆副作用有多重要？

这是 Cordis 与传统 DI 容器的**核心区别**，所有上下文变更最终都归结为这一个原语。
- **基本用法**：`ctx.effect(() => { ... return () => 清理逻辑 })`
- **自动清理**：加载时执行主体，卸载时执行返回的 disposer，开发者永远不用手动调用
- **内置 API 都是 effect**：
  - `ctx.on()` 监听器随插件卸载自动移除
  - `ctx.plugin()` 子插件递归卸载
  - 服务注册随提供方消失自动注销
- **铁律**：凡是自己创建、Cordis 不管的资源，都包进 `ctx.effect()`
- **带来的能力**：热重载（HMR）、故障自动恢复、测试隔离
- **改配置不用重启原理**：旧插件卸载（所有 effect 回滚）→ 新插件加载，进程不重启

#### 第五个概念：服务与注入怎么实现响应式依赖？

消费方只声明名字不 import 实现，**服务可随时出现消失，依赖方自动重载**。
- **服务注册**：继承 Service 类，构造函数中指定名字，其他插件通过 `ctx.xxx` 访问
- **依赖声明**：`export const inject = ['greeter']`，插件保持 PENDING 直到所有服务就绪
- **与传统 DI 本质区别**：
  - 传统 DI：假设服务一旦绑定就一直在
  - Cordis：假设服务可以随时出现也可以随时消失
- **自动联动**：提供方卸载 → 依赖方自动卸载（effect 回滚）；提供方恢复 → 依赖方自动重载
- **配套机制**：
  - `ctx.isolate(key, realm)` = 隔离，不同作用域用独立服务实例
  - `ctx.intercept(key, meta)` = 拦截，外层约束组件如何使用依赖

#### 事件系统有哪些分发模式？

共 5 种模式，**waterfall 决策链是 DSH 用得最多的模式**。

| 模式 | 语义 |
| :--- | :--- |
| emit | 同步广播，不收集返回值 |
| parallel | 所有监听器并发执行并等待 |
| serial | 按序执行，第一个非空返回值胜出 |
| bail | serial 的同步版本 |
| waterfall | 环绕中间件，可否决可放行 |
- **waterfall 本质**：把 Koa/Express 中间件搬进事件系统，多个插件组成决策链
- **否决机制**：不调用 `next()` = 短路，下游默认行为不执行
- **DSH 纪律**：只负责观察记录的监听器必须调用 `next()`，否则会吞掉下游
- **DSH 实例**：工具执行管道 `tools/pre-execute → tools/execute → tools/post-execute`

#### Schema 与声明式组合怎么理解？

配置即程序，**修改配置 = 局部热替换，无需重启**。
- **关键配置项**：
  - `id` = 稳定身份，带 id 才能精准增量更新
  - `disabled` = 保留条目但不挂载，改回后自动加载
  - `group` = 把一组插件打包成单元整体装卸
- **Schema 校验**：插件用 schema 声明配置结构，配置非法则加载失败，**插件绝不会在配置不完整时半启动**
- **`!!js` 表达式**：DSH 扩展支持运行时求值表达式（如读取环境变量）

### 🚀 在 DeepSeek Harness 里怎么用 Cordis？

**一切皆插件**，约二十行启动代码搭起整个应用，其余全部来自配置树。

#### DSH 的启动流程有多精简？

根 Context 只做三件事，**其余一切来自配置树**。
- **启动三步**：创建根 Context → 挂载 Loader 插件 → 读取配置树并等待稳定
- **代码量**：boot 函数约二十行
- **审计机制**：不允许条目半死不活，启动后断言所有条目激活

#### Profile 分层配置是怎么工作的？

配置树从空根开始，**按顺序叠加多层 patch，后写覆盖先写**。
- **叠加顺序（从底到顶）**：
  1. 空根（cordis.yml = []）
  2. `@deepseek-ai/dsh-base`：一次 insert 几十个核心插件
  3. `@deepseek-ai/dsh-web-app`：Web 界面相关插件
  4. profile 的 `cordis.patch.yml`：用户覆盖层
  5. `$DSH_HOME/cordis.patch.yml`：机器级覆盖层
  6. `--patch` 命令行参数：临时生效
- **Bundle（组合包）**：一个 npm 包，通过 `dsh.bundle.patch` 声明 patch 文件
- **核心优势**：改应用 = 叠一层 patch，不 fork、不改包、不重启

#### 工具流水线是怎么搭的？

Agent 的能力边界是 `ctx.tools` 服务，**注册一个工具本质就是一个 Cordis 插件**。
- **注册方式**：`inject: ['tools']` 等待注册表就绪 → `ctx.tools.register()` 注册
- **自动注销**：注册即 effect，插件卸载时工具自动从注册表移除
- **观察机制**：`tools/result` 事件让任何插件都能观察每次工具调用
- **内置工具**：`bash`、`read`、`grep`、`subagent` 等全部挂在 `ctx.tools` 上

#### 什么是「自指的 Cordis 工具集」？

Agent 可以检查并改装自己的运行时，**是「可进化 Agent」的雏形**。
- **五个工具**：
  - `cordis_inspect` = 只读巡检当前进程（服务、fiber、工具、契约）
  - `cordis_define` = 现场定义小插件包（宿主半 + 浏览器半），只记录不执行
  - `cordis_run` = 沙箱执行宿主半，推送浏览器半到网页
  - `cordis_stop` / `cordis_undefine` = 卸载动态包
- **双半插件设计**：宿主半跑服务端管逻辑，浏览器半跑网页管 UI，通过 `host.call` 做 RPC
- **前端也是插件**：`dsh-client-ui-*` 系列几十个包，浏览器里运行独立 Cordis 客户端运行时
- **信任立场**：动态包与 bash 同权，沙箱隔离全局但不构成安全边界

### 🧰 在 DSH 里能开发什么，有哪些槽位？

扩展点不是 API 列表，而是 **Cordis 服务注册表**，可注册新服务也可替换已有服务。

#### 主要有哪些扩展槽位？

按类别整理的常用槽位（`ctx.xxx`）：

| 类别 | 槽位举例 | 现有提供方 |
| :--- | :--- | :--- |
| 执行 | shell、codeRuntime、lsp | bash-local、E2B、code-runtime-worker |
| 模型 | llm | llm-deepseek、llm-pi-ai、llm-replay |
| 智能 | agents、agentLoop、subagents | agent-loop、subagent-spawn、ACP |
| 数据 | sessions、storage、sessionQuery | jsonl、sqlite、attachment-local |
| 环境 | fs、web、credentials | fs-local、web-search-deepseek/exa |
| 治理 | tools、approval、sandboxPolicy | 所有 dsh-tool-*、permission-presets |
| 编排 | goals、jobs、workflowEngine | dsh-goal、dsh-jobs-local |
| 自指 | dynamicCordisRunner、cordisInspect | cordis-host-runner |
| 前端 | slots、clientModules、theme | dsh-client-ui-* 系列 |

#### 可替换能力的设计模式是什么？

**三种角色分离**，换提供方只改一行配置，Definition 和 Consumer 保持不变。
- **Service Definition**：只声明服务与类型，几乎不变
- **Service Provider**：具体实现，可独立替换（如 bash-local → bash-sandbox）
- **Consumer**：消费方/工具，把能力暴露成 Agent 可调用的工具
- **互不依赖**：Provider 与 Consumer 互不依赖，都只依赖 Definition
- **自动重载**：换提供方 = 改一行 cordis.yml，依赖方自动卸载重载

#### 插件有哪几种安装方式？

三种入口，**从最快到最可复用**。
1. **patch 覆盖层**：最快，`dsh web --patch ./my-plugins.yml` 临时插入
2. **profile 的 cordis.patch.yml**：常驻生效的用户层
3. **bundle 包**：打包成 npm 包，声明 `dsh.bundle.patch`，可复用组合包

#### 现在已有多少插件生态？

截至 2026 年 8 月，社区精选列表 **awesome-dsh-plugin 收录 174 个**可通过 `dsh plugin add` 安装的插件。
- **内置插件四类**：
  - 工具类：tool-bash、tool-fs、tool-web、tool-subagent、tool-cordis 等
  - 提供方类：模型适配器、shell/fs 提供方、搜索源、持久化后端等
  - 系统类：上下文压缩、token 计量、权限预设、计划模式、审批管道等
  - 前端类：dsh-client-ui-* 数十个包（设置页、任务面板、主题等）
- **社区代表案例**：Agent Teams 多智能体团队协作插件、主题皮肤插件等

#### 有哪些「惊艳」的插件方向？

以下都建立在 DSH 现成机制上，**靠插一个插件实现而不是改框架**。
1. **会写插件的插件**：运行时动态挂载/更新/移除其他配置条目 + cordis_define/run = 自进化闭环
2. **会话级隔离「分身」**：`ctx.isolate` + `agentPresets` = 一个进程跑多个虚拟 Harness
3. **生产环境不停机换引擎**：patch 层替换提供方 + service broker 模式 = 灰度与滚动切换
4. **策略网关**：waterfall 事件串起审批→权限→限流→审计，新增策略 = 新增监听器插件
5. **专家 Agent 池**：基于 `ctx.subagents` 构建常驻子 Agent，从一次性工具升级为常驻服务
6. **分层记忆系统**：在 sessionProjections 上实现工作记忆、长期记忆与摘要折叠
7. **浏览器双半插件**：动态包同时携带宿主与浏览器半，现场注入 UI 面板，用完即卸
8. **工作流即插件**：在 workflowEngine 上注册新编排范式，多 Agent 协作方式本身可组合

### 📜 88 页论文讲了什么？

把 Cordis 核心机制**形式化并证明构成新的编程范式**，不是说明书而是定义、定理与证明。

#### 论文要解决什么核心问题？

动态组合（运行时装卸组件）**缺乏形式基础**，Cordis 用两个运行时机制补上。
- **两个正交维度**：
  - 时间维（temporal）：组件移除时，对共享环境的修改必须完整安全逆转
  - 空间维（spatial）：组件必须能声明、发现、解析相互依赖
- **传统粗粒度替代**：操作系统和容器编排用进程粒度 + 服务粒度解决，但代价沉重（丢状态、重建慢、跨地址空间）
- **VS Code 反例**：前 100 个热门扩展里 87 个含可执行代码，但无法运行时卸载单个扩展，必须重启整个宿主

#### 两大理论支柱是什么？

把 **effect（效应）与 coeffect（余效应）** 从编译期静态分析提升为运行时机制。
- **effect**：描述「计算对环境做了什么」（写文件、发消息），源自 Moggi 的 monad 理论
- **coeffect**：描述「计算对环境要求什么」（读配置、依赖服务），是 effect 的对偶
- **关键创新**：传统上都是编译期静态工具，Cordis 论文把它们提升为运行时机制，适应组件动态到达离开的场景

#### 可逆副作用怎么从理论上保证？

每个变换都携带逆，**恢复是结构保证而非开发者自觉**。
- **核心建模**：effect 函数作用于上下文 Γ，返回新上下文 + 逆函数（undo）
- **效应上下文 ∂Γ = (γ, φ)**：
  - `γ` = 当前状态
  - `φ` = 累加器，所有 effect 逆的复合
- **两个操作**：
  - `track` = 执行 effect 时把逆复合进累加器
  - `recover` = 卸载时应用累加器回到初始状态（`φ(γ) = γ0` 健全性不变量）
- **逆的顺序**：按相反顺序累积（twisted composition），先执行的后撤销，天然 LIFO
- **三大关键性质**：
  1. **精确恢复**：LIFO 撤销时，每个逆面对自己执行时的状态，一切状态被还原（Theorem 7, 16）
  2. **独立性**：不同 key 上的操作天然独立，可任意顺序撤销，这是单独撤掉一个组件的理论基础（Corollary 21）
  3. **观察等价**：恢复语义是「任何观察者都看不出区别」（≃），不是字面相等，让可逆性在真实系统里可成立

#### 响应式余效应怎么从理论上保证？

依赖是类型化的表，**满足性变化在每个 effect 边界都可被检测**。
- **余效应上下文 Σ**：类型化的部分函数，每个依赖键 k 映射到类型 V_k 的值
- **规范（specification）**：组件声明依赖集合 d，系统判定满足性 `σ ⊨ d`
- **三类变化**：
  - `activating` = 之前不满足，现在满足了 → 触发组件执行
  - `deactivating` = 之前满足，现在不满足了 → 触发组件恢复
  - `neutral` = 与满足性无关 → 无动作
- **inject 的数学形式**：`inject: ['greeter']` = 声明 `d = {greeter}`，fiber 保持 PENDING 直到满足
- **两个配套机制的形式化**：
  - 隔离（isolate）= 运行时 ad-hoc 多态，同一键不同上下文解析到不同值
  - 拦截（intercept）= 给依赖访问附加元数据，外层约束使用方式

#### 什么是 Context 范式？

**统一上下文 = 函数式的可追踪性 + 命令式的易用性**，是独立的第三极编程范式。

| 范式传统 | 代表 | 优点 | 代价 |
| :--- | :--- | :--- | :--- |
| 显式状态传递（函数式） | State monad、代数效应 | 效果类型可见、可等式推理 | 每个函数传状态参数，monad 堆叠样板爆炸 |
| 隐式变更（命令式/OOP） | React useEffect、Spring | 易用、无样板 | effect 靠调用顺序标识，依赖是全局注册表+null检查 |
- **上下文类型**：自相似递归类型 `Γ∞ = μΓ. Γ × (Γ → Γ) × Σ`
  - 当前状态（递归）
  - 累加器（恢复本层 effect）
  - 依赖表（coeffect 信息）
- **加载 = 插电**：执行其 effect，累加到 φ
- **卸载 = 拔电**：应用 φ 恢复，不影响其他组件
- **核心主张**：正确卸载、正确接线从开发者纪律变成定理

#### 五条元理论性质是什么？

从局部保证推广到全局保证，**支撑整个系统的正确性**。

| 性质 | 工程意义 |
| :--- | :--- |
| Preservation（保型） | 状态机不会走到非法状态 |
| Temporal composability | 单个插件可热卸载，不影响邻居（Corollary 62） |
| Spatial composability | 提供方离开前，依赖它的 fiber 先被停用（Theorem 63） |
| Progress（进展） | 配置更新一定会收敛，不会卡死（Theorem 66） |
| Confluence（汇合） | 稳定状态只由最终配置决定，与中间顺序无关（Theorem 73） |
- **Progress 前提**：precedence 关系 ≺ 必须无环 = 依赖图不能成环，这是 Cordis 拒绝循环依赖的原因
- **Confluence 直接收益**：Loader 可以对配置做增量对账而不用担心顺序，无论先装谁后卸谁，最终状态都一样

#### 理论怎么对应到实际代码？

完整的理论→代码映射，**HMR 不需要开发者标注 accept 边界**。
- **配置对账（reconciliation）**：按字段差异选最小操作，id/url 变了重建，config 交给组件 diff，disabled 卸载重载
- **HMR 三阶段**：
  1. 依赖图不动点分类模块 accept/decline
  2. 按 entry 传递依赖树检测过期条目
  3. 事务性重载：备份缓存 → 逐个 dispose 旧 fiber → 挂载新 fiber，失败则回滚
- **HMR 优势**：不需要开发者标注 accept 边界（对比 Webpack/Vite），因为 fiber 本身就界定了组件全部效果的边界
- **工程延伸**：
  - 系统边界：`ctx.intercept` 可把外部位置包装成可逆操作，边界向内移动
  - 补偿：对无法逆转的「发射」（邮件、扣款），用应用级补偿动作替代，按 LIFO 组合
  - 服务多路复用：service broker 模式 = 多个提供方共存，broker 分发请求，实现负载均衡、滚动更新、跨进程调用

#### 和其他系统比有什么不一样？

沿着时间维（卸载）和空间维（依赖）两个轴，Cordis **两维同时由运行时承担**。

| 系统 | 时间维（卸载） | 空间维（依赖） | 核心差距 |
| :--- | :--- | :--- | :--- |
| 传统 DI（Spring） | 无生命周期管理 | 全局注册表+类型转换 | 绑定即永久，依赖隐式 |
| React useEffect | 可清理但目标隐式 | 静态依赖数组 | 绑死在渲染模型上 |
| OSGi | 服务可卸载 | 服务注册表模型 | 有动态机制，无响应式语义 |
| VS Code | 无法热卸载，需重启宿主 | 几乎没人用依赖机制 | 只能整宿主重启 |
| 微服务/容器 | 进程粒度重启，丢全部状态 | 编排器粒度 | 粒度错配 |
| ZIO/Effect-TS | 追踪靠 monad 嵌入 | 一次性解释装配 | 不能覆盖式追踪普通代码 |
| 代数效应（Effekt） | 静态类型层纪律 | 静态解析 | 目的不同：为解释而非追踪逆转 |
| Webpack/Vite HMR | 需人工标注 accept 边界 | — | 替换边界靠人工声明 |
| **Cordis** | **每个变换携带逆，恢复是定理** | **类型化表，自动重连是定理** | **时间空间两维同时运行时承担** |

#### 论文结论指向什么未来方向？

**自进化 Agent 运行时（self-evolving agent harnesses）** 是核心验证方向。
- AI 在少有人监督下持续生成并替换自己的组件
- 需要时间维（快速替换下的完整恢复保证）+ 空间维（频繁拓扑变化下的依赖协调保证）
- DSH 的 `cordis_define`、`cordis_run` 正是这一方向的具体实现

### 🌍 Cordis 生态有多大，不止 Koishi 吗？

从 QQ 机器人框架内核成长为**通用应用框架**，已有大规模实战验证。

#### Koishi 生态规模如何？

四年积累 **4000+ 社区插件**，是 Cordis 的第一个实战平台。
- **npm 数据（2026 年 8 月）**：
  - `@koishijs` 官方 scope：155 个包（112 个插件 + 19 个平台适配器）
  - 社区 `koishi-plugin-*` 前缀：约 3951 个包
  - `koishi` 年下载约 34 万次，`cordis` 年下载约 51 万次（周均约 1 万）
- **GitHub 数据**：`koishijs/koishi` 约 5800 star，`cordiverse/cordis` 约 2400 star
- **官方认可**：Koishi 以组织身份出现在中科院软件所「开源之夏」2025 项目列表
- **版本现状**：Koishi 目前仍使用 Cordis 3.x，论文与 DSH 使用 4.x
- **跨作者协作验证**：插件与其依赖通常由不同作者编写，双方只通过服务契约协调

#### 通用生态 @cordisjs 有什么？

`@cordisjs` scope 下现有 **101 个包**，覆盖通用应用框架所需全部组件。
- **核心机制**：loader、hmr、schema、timer、logger 等
- **服务端**：plugin-server（含 acl、proxy、static、webui）、plugin-http
- **数据**：plugin-database 及 sqlite、mysql、postgres、mongo、memory 驱动
- **业务设施**：mail、sms、sso（十几家登录方式）、webui 控制台、market 插件市场、cli、脚手架
- **定位证明**：Cordis 不是为 Koishi 定制的内核，而是真正通用的应用框架

#### 生态背后有哪几个关键优势？
- **小且可审计**：核心几千行 TypeScript，DSH 整体 vendor 进仓库并做约 18 处本地修改
- **实战验证**：经历上千插件并发运行考验，注册注销边角问题被长期实战覆盖
- **TypeScript-first**：声明合并让扩展点全链路类型安全，类型系统本身变成 Agent 的操作手册