# L-78 · 外部模板里的「本机探测结果」必须在本机复测（2026-12-04）

> 触发：文博转来 WorkBuddy 出的《OpenClaw → WorkBuddy 职能交接清单》模板，要求我作为 OpenClaw 侧按 12 项盘点输出。
> 结果：模板 §五 的「本机探测结果」**4 条里 3 条与实际不符** —— 若直接采信，会得出「这些职能不存在」的错误结论。

---

## 一、现象

模板 §五 声称在「当前这台 Mac」上探测到：

| 模板 §五 的说法 | 本机实测 | 判定 |
|:---|:---|:---|
| 未发现 ~/.openclaw/skills/ | **存在**，88 个 skill 目录 / 46 个 SKILL.md | ❌ 误判 |
| 未发现 ~/.openclaw/cron/ | **存在**（jobs.json 已迁移到 sqlite，cron_jobs 表 98 条）| ❌ 误判 |
| 未发现 ~/.openclaw/memory/ | **存在**，但实际在 agent-scoped 下（745 个 md）| ❌ 路径不同 |
| 未发现 ~/clawd 工作区 | 本机是 ~/.openclaw/workspace/agents/<agent-id>/ | ⚠️ 布局不同 |
| openclaw.json 配了 getnote 技能 | ✅ 属实 | ✅ 一致 |

模板自己也带了警示：「如果你的 OpenClaw 实际运行在另一台 Mac mini、另一个 macOS 用户下，或使用了自定义路径，请在那台机器上执行」。

**但警示只提「路径不同」，没说「整段探测结论可能是另一个 profile 的」。**

---

## 二、根因：探测发生在另一个 macOS 用户 profile

本机真实布局（agent-scoped）：

```
~/.openclaw/workspace/agents/<agent-id>/     ← 16 个 agent 各自的完整工作区
~/.openclaw/workspace-agents/<name>/          ← 另有 17 个
~/.openclaw/skills/                          ← 全局 88 个 skill（46 个 SKILL.md）
~/.openclaw/state/openclaw.sqlite             ← cron live 存储（cron_jobs 98 条）
~/.openclaw/cron/jobs.json.migrated           ← 旧存储，已迁移
```

而模板 §五 用的是 **通用路径**（~/.openclaw/workspace/SOUL.md、~/.openclaw/skills/、~/.openclaw/cron/jobs.json），
并且报告「这些目录不存在」—— 说明探测方看到的是**另一套 profile**（或另一台机器 / 另一个 HOME）。

---

## 三、治本清单

| # | 规则 |
|:---:|:---|
L-78.1 | **外部模板里的「本机探测结果」必须在本机复测**，尤其是「不存在 / 未发现」这类否定结论 —— 否定结论最难被质疑，也最危险 |
L-78.2 | **「未发现」≠「不存在」**，先确认探测方用的 HOME / 用户 / 路径前缀是否与本机一致 |
L-78.3 | **盘点前先固化本机布局地图**（哪套目录是 live、哪些是 .migrated 历史、哪些是 agent-scoped），否则会把历史目录当 live |
L-78.4 | **迁移文档的通用路径必须给映射表**，不能直接照抄对方模板里的路径 |
L-78.5 | **「不适用」要写进文档并给理由**（本机 Heartbeat 是空文件 → 明确标 N/A + 不迁 + 别凭空造），避免对方凭空补一个无意义的自动化 |

---

## 四、本次盘点的实测结论（12 项，全部实测）

| 项 | 本机实况 | 可否映射 WorkBuddy |
|:---|:---|:---|
1 身份人格 | SOUL 8.5KB + IDENTITY 4.0KB（agent-scoped）| ✅ |
2 用户画像 | USER.md 5.1KB，**含禁忌清单** | ✅ |
3 记忆 | MEMORY.md 21KB + 745 个 md；RAG 另为 Chroma+bge-m3 独立栈 | ✅（铁律段整段搬）|
4 Skills | 全局 88 目录/46 SKILL.md + agent 5 目录/2 SKILL.md（rss-intelligence 含 79 个 .py）| ✅（核硬编码路径）|
5 Cron | 29 条（19 启用），**argv 全硬编码本机** | ⚠️ **仅 8 条产出类可迁**，11 条采集类留本机 |
6 Heartbeat | **空文件（未启用）** | ☑ N/A 不迁 |
7 渠道 | feishu enabled，10 账号；lark-cli **user 身份 missing**（靠 bot 回退）| ✅ 重新授权 |
8 子 Agent | 17 个；本次仅 nick_fury | ✅ 只映 nick_fury 职能 |
9 凭据 | getnote(2 键) + gh 登录态 + lark-cli + credentials(1) + mcp(1，**当前不可用**) | ✅ 重新授权，不传明文 |
10 项目待办 | tasks.json + daily 待办 + registry 未闭环 10+ 项 | ✅ 未闭环项逐条带 |
11 Hooks | 仅 internal 2 项；**真规则藏在 shell 脚本内** | ✅ 随 Skill 搬 |
12 其他 | 网关 18789/loopback/token、插件 9 个、MCP 1 个 | 逐项确认，多为 N/A |

---

## 五、边界守住

- ✅ 本盘点**只读**：仅 ls / find / sqlite 只读查询 / openclaw cron list，**未改任何配置、未停用任何任务、未输出任何凭据明文**
- ✅ 唯一写入是**新增**盘点文档 + 镜像副本
- ✅ 凭据只列名称 / 类型 / 位置（模板 §六 要求已遵守）

---

## 六、产物

| 产物 | 路径 |
|:---|:---|
| **12 项盘点输出** | ~/.openclaw/workspace-agents/migration-workbuddy/FUNCTIONS_INVENTORY_20261204.md（19.8KB · 12 项 · 42 个复选框）|
| 交接方案 v2 | ~/.openclaw/workspace-agents/migration-workbuddy/HANDOVER.md（27.9KB）|
| 机读清单 | HANDOVER_INVENTORY.json |
| 镜像 | 05_AgentOutput/agent_work/Nick/FUNCTIONS_INVENTORY_20261204.md |

---

🕵️ nick_fury · 2026-12-04 09:50 CST · L-78 族 5 子条
