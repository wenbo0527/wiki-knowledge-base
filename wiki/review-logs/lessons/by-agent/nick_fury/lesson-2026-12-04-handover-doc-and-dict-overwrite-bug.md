# L-77 · 迁移文档生成 + 字典同名覆盖的静默坑（2026-12-04）

> 触发场景：文博要求"生成工作迁移文档，把你承接的工作转移给 workbuddy"。
> 结果：文档已生成（26KB + 机读 JSON），过程中修掉一个**会产出错误迁移指令**的静默 bug。
> 关联：上一轮网关重启后 **CLI 恢复了** —— 此前 4 天"建不了 cron"的阻塞已解除。

---

## 一、根因：`by_name` 字典被同名 cron 覆盖（L-77.1）

SQLite 里 `cron_jobs` 存在**同名一启一停**的两条：

| 名称 | ID | 计划 | 状态 |
|:---|:---|:---|:---:|
| `daily·report·c3` | `cf8e874c` | `0 9 * * *` | ✅ enabled |
| `daily·report·c3` | `929a8003` | `0 21 * * *` | ⚪ disabled |
| `tech·briefing` | `fdb0a090` | `35 8 * * *` | ✅ enabled |
| `tech·briefing` | （另一条）| `35 8 * * *` | ⚪ disabled |

初版生成器用 `{c["name"]: c for c in crons}` 建索引 —— **后写入的 disabled 那条覆盖了 enabled 那条**。
结果：迁移文档里 `daily·report·c3` 的 **ID 和计划全是停用那条的**，
若照此执行，会创建出一个 **`0 21 * * *`（而不是 `0 9 * * *`）的重复任务**，且漏掉真正在跑的那条。

**治本**（按优先级保留，而不是无脑覆盖）：

```python
by_name = {}
for c in crons:
    cur = by_name.get(c["name"])
    if cur is None or (c["enabled"] and not cur["enabled"]):
        by_name[c["name"]] = c
```

> ⚠️ 这与 L-71.1（GraphQL rc=1 丢整批数据）、L-76.6（`str.replace` 静默未命中）**是同一类病**：
> **"看起来成功、实际结果错"**。凡是「用一条记录覆盖另一条」的操作，必须显式定义**谁优先**。

---

## 二、迁移文档的方法论（L-77.2~L-77.5）

| # | 规则 | 本次落地 |
|:---:|:---|:---|
| L-77.2 | **迁移文档必须由脚本从权威源渲染，不手抄**。cron 清单从 `openclaw.sqlite` 的 `cron_jobs` 表直接读 + `openclaw cron list` 交叉验证 | 29 条 ID / 计划 / argv 全部实测，**与 CLI 输出逐条对齐** |
| L-77.3 | **迁移文档必须同时给「人读版」和「机读版」** | `HANDOVER.md`（26KB）+ `HANDOVER_INVENTORY.json`（含可直接驱动迁移脚本的 `migration_commands`）|
| L-77.4 | **路径替换是迁移的头号坑，必须在文档里显式警告并预先生成替换后的命令** | 29 条 argv **全部硬编码** `nick_fury` 路径；文档直接给出替换后的 `openclaw cron add` 命令 + 迁移后 `grep -c nick_fury` 应为 0 的校验 |
| L-77.5 | **迁移文档要写「什么不做」，不只写「做什么」** | 单列「10 个停用任务」及原因 + 「风险清单」10 条 + 「未完成事项移交」8 项 + 「验收标准」5 条 |

---

## 三、迁移中最易被漏掉的 4 类隐性依赖（L-77.6）

| 类型 | 本次发现 | 判据 |
|:---|:---|:---|
| **副本分叉** | `scripts/github_tracker.py` 与 `skills/rss-intelligence/scripts/github_tracker.py` 内容相同路径不同，**cron argv 指向后者** | 改任一份必须同步另一份（L-73.5）|
| **全局路径共享** | `wiki·auto·commit` 的 argv 是 `/Users/wenbo/.nickfury/scripts/wiki_auto_commit.sh`，**不在 agent 工作区内** | 两 agent 共用 → 迁移后可能双跑双提交 |
| **投递目标** | 29 条全部投给**文博本人** open_id（`ou_ca04de68a...`），`mode=announce` | 若 workbuddy 服务他人，投递目标必须改 |
| **凭据归属** | `.getnote_env`（Get 笔记 API key）是 nick_fury 私密配置 | 复制还是各自持有，需文博定 |

---

## 四、边界守住

- ✅ **只读盘点 + 新增文档**：未改任何 cron、未建 agent、未动飞书账号、未停用任何任务
- ✅ 迁移命令只是**写在文档里**，未执行（建 agent / 建飞书账号是文博的决策）
- ✅ 数据全部来自实测（sqlite + CLI + 文件系统），报告标注了数据截止时间与来源（L-37/L-38）

---

## 五、产物

| 产物 | 路径 |
|:---|:---|
| 迁移文档（人读） | `~/.openclaw/workspace-agents/migration-workbuddy/HANDOVER.md`（26 KB）|
| 机读清单 | `~/.openclaw/workspace-agents/migration-workbuddy/HANDOVER_INVENTORY.json` |
| 副本 | `05_AgentOutput/agent_work/Nick/HANDOVER_nick_fury_to_workbuddy_20261204.md` |
| 生成器 | `scripts/gen_handover_workbuddy.py`（可重跑，随 cron 库变化重生成）|
| 先例参照 | `~/.openclaw/workspace-agents/migration-zhongli/`（钟离迁移先例）|

---

## 六、遗留（未做，需文博决策）

| # | 事项 | 为什么没做 |
|:---:|:---|:---|
| 1 | 创建 workbuddy agent | 属组织决策，不是我的执行范围 |
| 2 | 建 workbuddy 飞书账号 | 需飞书开放平台授权 |
| 3 | 实际执行 cron 迁移 | 等 agent + 账号就绪后再做，否则会跑空 |
| 4 | `cron.argv.watchdog` 当前 error | 迁移前应先修（它专门防 argv 失效）|

---

🕵️ nick_fury · 2026-12-04 09:30 CST · L-77 族 6 子条

---

## 七、v2 修订（2026-12-04 09:17 文博澄清后）· L-77.7

### 7.1 初版前提错了：把「同名」当成了「同类」

初版交接文档（v1）建立在一个**未经确认的假设**上：

> 假设 workbuddy = OpenClaw 内部待新建的 agent → 于是主线写成「建 agent + 建飞书账号 + 迁 cron argv」

文博澄清后：**workbuddy 是腾讯的 Agent 应用**（原 CoBuddy，PM Jason/汪胜杰），
是**外部平台**，**跑不了我这台 Mac 上的 cron 与脚本**。

→ v1 的主线**整体作废**：不需要建 agent、不需要建飞书账号、不需要迁 argv。

### 7.2 正确形态：三层分离（v2 主体）

| 层 | 内容 | 能否移交 | 形态 |
|:---|:---|:---:|:---|
| L1 判断层 | 4 框架分析、投资评分、阈值与分类法、推送铁律、巡检判据 | 🟢 | WorkBuddy **Skill / Prompt** |
| L2 知识层 | Wiki insights / lessons / topics | 🟢 | WorkBuddy **知识库** |
| L3 执行层 | 29 cron / 35 脚本 / 抓取落盘推送 | 🔴 | **留 OpenClaw**，产出经接口喂过去 |

**分工依据**（全部来自本地 8 条 WorkBuddy 研究，非推测）：
- WorkBuddy「偏办公场景，兼容企微/飞书/钉钉，内置多种办公技能」→ 交互式产出主场
- 「需要 Agent 长期在线、稳定运行的」更适合 OpenClaw → 采集/落盘/巡检留本地
- WorkBuddy 有 **Skill 机制**（实测 5 个产品经理 Skill）→ L1 的天然载体就是 Skill

### 7.3 教训 L-77.7：交接前必须确认接收方的**真实性质**，不能靠同名推断

**症状**：双方都叫「workbuddy」，我默认它是同类（OpenClaw agent），
于是整份文档的**主线、步骤、风险、验收标准全部基于错误前提**。

**治本**：
1. 接收方**同名 ≠ 同类** —— 动手前先问「它是什么、跑在哪、能不能访问我的运行环境」
2. 交接文档的**主线由接收方性质决定**，不是由交接方资产决定
3. 发现自己前提错了，**推翻重写而不是打补丁**（v1 保留在 §附录A 作为「若改为内建 agent」的备用方案）

### 7.4 v2 产物

| 产物 | 路径 |
|:---|:---|
| 交接文档 v2 | `~/.openclaw/workspace-agents/migration-workbuddy/HANDOVER.md`（27.9 KB · 10 节）|
| 机读清单 v2 | `HANDOVER_INVENTORY.json`（含 `keep_local` 11 / `method_only` 8 / `handover_commands` 19）|
| 生成器 | `scripts/gen_handover_workbuddy.py`（可重跑）|

> v1 的 cron 迁移命令**没有浪费** —— 降级为「附录 A · 备用方案：若改为在 OpenClaw 内建 workbuddy agent」，
> 路径替换已预先做好（19 条零残留）。**换个前提，旧工作仍有价值**。

---

🕵️ nick_fury · 2026-12-04 09:45 CST · L-77 族 7 子条（v2 修订）
