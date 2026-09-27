# DeepSeek Harness Agent Loop 深度解析：Turn 与 Step 的执行边界

> 来源: Get 笔记
> 知识库: ai-practice (AI实践日志)
> KB 等级: ⭐self
> KB ID: K0BVyZM0
> 原始 ID: 1922411777401979976
> 创建时间: 2026-09-26 09:18:06
> 同步时间: 2026-09-27T06:00:30.490639

### 🔄 Agent 执行一次任务，背后发生了什么？

表面是**一问一答**，实际 Runtime 里有**多次模型调用 + 多批工具调用 + 中途新消息**。
- **核心机制**：DeepSeek Harness 用 **Agent Loop** 管理整个执行过程。
- **两个关键概念**：
  - **Turn** = 一次对话（处理同一条用户请求的完整周期）
  - **Step** = 对话里的一次执行步骤（一次模型调用 + 它触发的工具执行）
  说白了，Turn 是「整轮任务」，Step 是「任务里的一小步」。
---
### 📏 Turn 和 Step 处理的不是同一层问题？

**Turn 管整体进度，Step 管单次调用**，两者边界不同。

| 维度 | Turn | Step |
| :--- | :--- | :--- |
| 生命周期 | `turn/start` → `turn/end` | `step/start` → `step/end` |
| 触发 | 一条排队用户消息启动 | 每次模型调用触发 |
| 数量关系 | 1 个 Turn 可包含多个 Step | 1 个 Step 对应 1 次模型调用 |
- **典型结构**（用户让 Agent 查配置并解释）：
  ```
  Turn 1
  ├── Step 1：模型决定调用搜索工具
  ├── Step 2：模型读取搜索到的文件
  └── Step 3：模型根据结果给出回答
  ```
- **设计目的**：Runtime 既要知道「一条请求整体有没有完成」，也要知道「当前这次模型调用进行到了哪里」。
- **队列规则**：只有当前 Turn 结束，下一条普通消息才会启动新 Turn。
---
### 🚪 一个 Turn 先打开，再决定要不要进入 Step？

**先开 Turn，再判断是否进入 Step**，有 Turn 不一定有 Step。
- **启动顺序**：
  1. `ReactLoopAgent.turn()` 开始 → 追加 `turn/start`
  2. 从 Inbox 领取消息：所有 `next-step` 消息 + `next-turn` 队列第一条
  3. 组装系统提示词、工具 Schema、运行时上下文
  4. 触发 `agent/pre-step`（插件可接纳/替换/拒绝）
- **结束条件（不进入 Step）**：
  - 插件返回 `reject` → Turn 以 `blocked` 结束
  - 消息被改成空数组 → Turn 直接关闭
- **队列规则**：一次只取一条普通消息，连续多条 `followup` 按队列依次处理，不会挤进同一个 Turn。
---
### ⚙️ 一个 Step 怎样完成一次模型调用？

**Step 内完成「配置调整 → 写入历史 → 模型请求 → 结果记录」**。
- **执行流程**：
  1. 进入 Step → `agent/request` 让插件调整模型配置
  2. `prepareCall()` 确认适配器
  3. 系统提示词 + 用户消息写入 Session → 派生完整历史 → 请求模型
  4. 模型输出记录为 `assistant/message`
- **关键细节**：
  - `agent/pre-step` 接纳消息 ≠ 消息已进入历史；路由解析期间取消，未提交的内容不会写入。
  - **请求失败**：插件可通过 `agent/request-error` 要求重试，重试仍属于当前 Step，不会重新领取 Inbox。
---
### 🛠️ 工具调用为什么会产生下一个 Step？

**工具结果写入后，当前 Step 结束，新 Step 开启让模型看到结果继续决策**。
- **无工具调用**：当前 Step 标记 `completed` → 检查 Turn 能否结束
- **有工具调用**：
  - 由 `executeToolCalls()` 执行，可**并行执行**，但 `tool/call`、`tool/result` 按调用顺序提交
  - 工具结果写入 Session → 当前 Step 结束 → 开启新 Step → 重新派生历史 → 模型可继续调用工具或生成最终回答
- **特殊控制**：工具可设置 `concludesTurn` 要求收尾，但不会越过已排队的 `next-step` 消息，工具上下文和 steering 仍会先处理。
---
### 📥 followup、steer、inject 从哪个边界生效？

**三种入口对应不同队列和生效时机，没有「立刻插入当前请求」**。

| 方法 | 进入队列 | 是否唤醒 Agent | 生效位置 |
| :--- | :--- | :--- | :--- |
| `followup()` | `next-turn` | 是 | 当前 Turn 结束后的新 Turn |
| `steer()` | `next-step` | 是 | 最近一次尚未领取消息的 Step |
| `inject()` | `next-step` | 否 | 下一次被其他输入推动的 Step |
- **`followup`**：普通下一轮请求，运行中在 `next-turn` 等待。
- **`steer`**：调整正在进行的任务，在下一个 Step 边界生效；Agent 空闲时也会启动 Turn。
- **`inject`**：只补充上下文，不唤醒空闲 Agent，等后续输入推动时才被领取。
- **领取规则**：`Inbox.claim()` 在 Step 准备阶段领取一批消息，之后到达的输入只能等后面的边界，避免模型请求构造到一半被并发修改。
---
### 🛑 Turn 结束前还会再检查一次？

**不会马上写 `turn/end`，会再检查一次有没有新的 steering 消息**。
- **候选结束原因**：模型给出普通回答、达到输出 Token 上限、工具要求结束 Turn。
- **结束前流程**：
  1. 若 `next-step` 已有消息 → 直接继续循环
  2. 若队列为空 → 触发 `agent/turn-stopping`
  3. 监听器可在此调用 `agent.steer()`
  4. 等监听器执行完 → 重新检查 Inbox
  5. 有新 `next-step` 就继续，没有才关闭 Turn
- **结束原因枚举**：`completed`、`max-tokens`、`blocked`、`aborted`、`error`、`interrupted`（进程崩溃恢复时补上）。
---
### ❌ 取消和错误也必须留下完整边界？

**无论正常、取消还是失败，`step/end` 和 `turn/end` 都会尽量补齐**。
- **取消行为**（`agent.cancel()`）：
  - 中止当前活动，默认清空两个 Inbox 队列
  - 已流式展示的文本 → 保存为带 `interrupted: true` 的 `assistant/message`
  - 未分发的工具调用 → 合成错误结果，避免回放时只有 Tool Call 没有结果
- **错误处理**：
  - 请求失败 → `agent/request-error`
  - 插件返回 `retry` → 原 Step 内重试
  - 无人处理 → Turn 以 `error` 结束
- **设计价值**：Session 保留的不只是聊天内容，还有任务走到了哪个 Turn、哪个 Step，以及为什么停下来。
---
### 💡 Agent Loop 的核心价值是什么？

**把「继续执行」从盲目循环变成明确判断，让执行过程可介入、可取消、可记录、可恢复**。
- **每次推进的判断条件**：
  - Inbox 有没有待处理消息
  - `agent/pre-step` 是否接纳输入
  - 模型是否返回 Tool Call
  - 工具是否要求结束
  - `agent/turn-stopping` 后有没有新 steering
  - 取消信号是否触发
- **扩展风险**：边界复杂，插件若分不清时机，可能导致消息提前生效、重复生效或一直留在 Inbox 里。
- **最终产出**：不是一串随意连接的模型调用，而是一段结构化、可追溯的执行过程。
---
### 📝 补充细节
- **并行执行的顺序保证**：工具可并行跑，但提交到 Session 的顺序严格按模型给出的调用顺序来。
- **重试不重复领消息**：Step 内重试不会重新从 Inbox 领消息，也不会重复提交已接纳的用户消息。
- **崩溃恢复机制**：进程崩溃后恢复未闭合的 Turn，会用 `interrupted` 原因补上结束边界。