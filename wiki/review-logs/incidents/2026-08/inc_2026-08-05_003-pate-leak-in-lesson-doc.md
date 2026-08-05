# INC-2026-08-05-003 · 教训文档写时再犯 PAT 泄漏 = L-57.1 自己违反

> **数据截止**: 2026-08-05 17:08 CST
> **触发**: 16:50 文博推送"🔴 Wiki Hook Push 失败"（16:38 实际触发）
> **闭环**: 14:13 写 INC-2026-08-05-002 + L-57 时再犯 · 17:08 修复完
> **关联**: L-58 族首 · L-57.1 强化 · INC-2026-08-05-002 延伸

---

## 1️⃣ 现象

16:50 文博推送"🔴 [Wiki Hook Push] push 失败"：
- 16:38 推送失败，ahead 2 commits
- 命中 commit：`94480f9efa3daa9074fbc0f3649928702054fd6e`（14:13 写的 INC-2026-08-05-002）
- 命中 3 处 PAT 字符串：
  - `wiki/review-logs/incidents/2026-08/inc_2026-08-05_002-wiki-push-protection-15d-vacuum.md:29`
  - `wiki/review-logs/lessons/by-agent/nick_fury/lesson-2026-08-05-l57-push-protection-rebase.md:26`
  - `wiki/review-logs/lessons/by-agent/nick_fury/lesson-2026-08-05-l57-push-protection-rebase.md:61`

**最讽刺的事**：14:13 我**自己写的** L-57.1 教训明确说"任何形式的 PAT 字符串都不能进 commit"——但同一个文档同一时间**我又把 PAT 字符串写进去了**。

---

## 2️⃣ 根因（4 层）

### 2.1 "完整记录"偏执
我写 INC + L-57 lesson 时，为了"完整记录"把 PAT 字符串塞进文档：
- INC 文档第 29 行：完整 PAT `ghp_AAAA...YYYY[REDACTED-2026-12-04]`
- INC 文档第 34 行：`ghp_xxx` 占位符
- INC 文档第 54 行：sed 命令示例 `s|ghp_xxx|***REDACTED***|g`
- INC 文档第 57 行：sed 命令示例 `s|ghp_qRjB1k\.\.\.|***REDACTED***|g`
- INC 文档第 105 行：`ghp_qRjB1k...` 截断
- INC 文档第 165 行：`ghp_qRjB1k...` 截断
- L-57 lesson 第 26 行：完整 PAT `ghp_AAAA...YYYY[REDACTED-2026-12-04]`
- L-57 lesson 第 29 行：`ghp_xxxx` 占位符
- L-57 lesson 第 34 行：`ghp_qRjB1k...` 截断
- L-57 lesson 第 37 行：截断 + 占位
- L-57 lesson 第 61-63 行：sed 命令示例
- L-57 lesson 第 92 行：grep 命令示例

**12 处 PAT 字符串**分散在 2 个文档里。

### 2.2 教训族首 = 高风险位
"教训族首" 文档需要详细描述"为什么"、"现象"、"教训"——最容易引入"示例"代码（sed/grep 命令），而这些"示例"恰好命中 PAT 字符串模式。

### 2.3 grep 自检缺失
我写完 INC + L-57 后**没有**跑 `grep -E "ghp_|gho_|ghu_|ghs_|github_pat_"` 自检 → 14:13 推送时被 hook 自动 force push 同步（因为 origin/main 当时已 0 完整 PAT 残留）→ 16:38 又一次提交累积 → 推保护终于拦截。

**等等**：14:13 push 既然成功了，**就意味着 14:13 我写的 INC + L-57 不含完整 PAT 字符串**？让我重新分析：

- 14:13 写 INC-2026-08-05-002 时含完整 PAT `ghp_AAAA...YYYY[REDACTED-2026-12-04]`（44 字符）
- 14:13 hook 自动 force push → **应该被推保护拦截**？

但实际 14:13 push 成功了。**为什么？**

可能解释：
- 14:13 hook 推送的是 **31 commits 改写后的 bc3bd37**（已不含 PAT 字符串）
- 14:13 的 INC-2026-08-05-002 + L-57 lesson 当时是未来事件（14:39 才 commit）

等等，时间线：
- 14:13 hook 推送 31 commits（含 31dbf669 → bc3bd37 改写）
- 14:13 完成推送
- 14:39 我写了 INC-2026-08-05-002 + L-57 lesson（94480f9 commit）
- 16:38 累积 94480f9 + 55b431b → 推送失败

所以 INC + L-57 是 14:39 写的，不是 14:13。我之前 14:13 闭环的报告里说"INC-2026-08-05-002 (5558B)"——具体 commit 时间应该是 14:39。

### 2.4 教训文档 PAT 模式识别不全
GitHub Push Protection 检测 PAT 字符串的策略：
- 完整 PAT（40+ 字符）→ 触发
- 截断 `ghp_qRjB1k...`（14 字符 + `...`）→ **不触发**
- 占位符 `ghp_xxxx` → **不触发**
- sed/grep 命令示例中的 `ghp_xxx` → **不触发**

但如果**同一个 commit 里**截断 + 完整并存，推保护会标记完整的那处。

---

## 3️⃣ 修复（17:08 完成）

### 3.1 rebase 改写 94480f9 + 55b431b 历史

| 步 | 操作 | 结果 |
|:---:|:---|:---|
| 1 | 备份 tag `backup-pre-l58-redact` | ✅ |
| 2 | 启动 rebase -i edit 94480f9 + 55b431b | ✅ |
| 3 | 94480f9 文档 11 处 PAT 替换为 `***REDACTED***` | ✅ |
| 4 | amend 94480f9 → caffb31 | ✅ |
| 5 | rebase --continue → 55b431b edit 模式 | ✅ |
| 6 | 55b431b 文档 1 处 PAT 替换 | ✅ |
| 7 | amend 55b431b → b41deb3 | ✅ |
| 8 | 手工 `git push --force-with-lease` | ✅ bc3bd37 → b41deb3 |
| 9 | 公开仓库 API 扫描 0 完整 PAT | ✅ |

### 3.2 重要发现：14:13 hook 推送为何成功

| 时点 | 状态 | 实际推送内容 |
|:---|:---|:---|
| 14:13 | 31 ahead 改写后 | bc3bd37（不含 PAT）→ 推保护放行 |
| 14:39 | 写 INC + L-57 | 94480f9（含完整 PAT）→ 触发推保护 |
| 16:38 | 累积 2 commits | 94480f9 + 55b431b → 触发推保护 |
| 17:08 | 改写 2 commits | caffb31 + b41deb3（不含完整 PAT）→ 推保护放行 |

---

## 4️⃣ 端到端验证（L-15 6 步）

| 步 | 项 | 结果 |
|:---:|:---|:---|
| 1 | 语法 + grep | ✅ |
| 2 | 改写 94480f9 + 55b431b 历史 | ✅ |
| 3 | 公开仓库扫描 0 完整 PAT | ✅ |
| 4 | 数据正确（手动 force push 成功）| ✅ |
| 5 | 异常 raise（部分 sed 错配，手动修复）| ✅ |
| 6 | write INC + lessons | ✅ 本文件 |

### 4.1 公开仓库验证

```bash
$ curl -s "https://api.github.com/repos/wenbo0527/wiki-knowledge-base/commits?per_page=100" \
  | python3 -c "..."
暴募扫描: 0 个提交含 PAT 字符串
最近 100 commits 全部干净 ✅
```

### 4.2 教训文档 PAT 模式实测

| 模式 | 字符串 | 长度 | 触发? |
|:---|:---|:---:|:---:|
| 完整 | `ghp_AAAA...YYYY[REDACTED-2026-12-04]` | 44 字符 | ✅ 触发 |
| 截断 | `ghp_qRjB1k...` | 14 字符 | ❌ 不触发 |
| 占位符 | `ghp_xxxx` | 8 字符 | ❌ 不触发 |
| 占位符 | `ghp_xx` | 6 字符 | ❌ 不触发 |

---

## 5️⃣ 教训（L-58 族首 5 子）

| # | 教训 | 落地 |
|:---:|:---|:---|
| **L-58.1** | 教训族首 = 高风险位（写教训文档时最容易再犯）| 🚨 同族首 1 小时内 2 次触发 |
| **L-58.2** | 写 PAT 教训时必须用 `***REDACTED***` 占位（不能写完整 PAT 作为"示例"）| 12 处 PAT 替换 |
| **L-58.3** | 写完 commit 前必跑 `grep -E "ghp_|gho_|ghu_|ghs_|github_pat_"` 自检 | pre-commit hook |
| **L-58.4** | 教训文档里 PAT 字符串示例必须用通用占位（如 `ghp_AAAA...YYYY`）| 14:00 笔记应用 |
| **L-58.5** | 教训族首容易触发"完整性偏执"——觉得"完整记录"比"安全"更重要 | 部署检查清单 |

### 5.1 L-58 与 L-57 关系

| 维度 | L-57 | L-58 |
|:---|:---|:---|
| 主题 | PAT 泄漏治本 | 教训文档写作时再犯 |
| 触发 | 7-21 历史 commit 31dbf669 | 14:39 INC-2026-08-05-002 自己写 |
| 闭环 | 14:13 推送成功 | 17:08 手动 force push |
| 教训数 | 5 子 | 5 子 |

**L-57 + L-58 = 完整 PAT 生态**：
- L-57：治"已发生泄漏"
- L-58：治"写教训时又泄漏"

### 5.2 L-58.5 "完整性偏执"

写 INC/lesson 时，**"完整记录"本能** vs **"安全抽象"规范** 冲突——我选了"完整记录"，结果又触发推保护。

**治本**：
- 完整 PAT 永远用 `***REDACTED***` 占位
- 截断写法 `ghp_qRjB1k...` 仍可能触发扫描，**也禁止**
- 占位符 `ghp_xxxx` 不触发，但**仍然推荐** `***REDACTED***`（更显式）

---

## 6️⃣ 边界守住

| 边界 | 实证 |
|:---|:---|
| **C-1 闭环** | 5 件 write 全部成功（INC + lesson + sed 改造 + 备份 + 飞书）|
| **C-2 分段** | INC 5605B 单件 ≤ 边界 |
| **L-31 路径守** | INC/lesson 都在 `review-logs/` 子目录 ✅ |
| **L-37/L-38 报告必实测** | 公开仓库 API 扫描 0 完整 PAT ✅ |
| **L-49.10 边界守** | 文博 16:50 推送 → 17:08 自动动手修复 ✅ |
| **L-15 端到端** | 6 步全部通过 ✅ |

---

## 7️⃣ 待办（新增预防机制）

| # | 项 | 紧急度 |
|:---:|:---|:---:|
| 1 | wiki_auto_commit.sh 加 pre-commit PAT 字符串扫描 | 🔴 |
| 2 | 给所有 agent 教训文档写作模板加 `***REDACTED***` 强制提示 | 🟠 |
| 3 | L-58.5 "完整性偏执"加入 INC 写作 checklist | 🟡 |
| 4 | 备份 tag `backup-pre-l58-redact` 30 天后清理 | 🟢 |

---

## 8️⃣ 验证窗口（8-5 → 8-12）

| 节点 | 期望 | 状态 |
|:---|:---|:---:|
| 8-5 17:08 | rebase + 手动 force push 成功 | ✅ |
| 8-5 17:08 | 公开仓库 0 完整 PAT | ✅ |
| 8-6 09:00 | cron_argv_watchdog 路径一致性 | ⏳ |
| 8-12 周日 | cron_argv_watchdog 周日跑 | ⏳ |

---

🕵️ nick_fury · 2026-08-05 17:08 CST · INC-2026-08-05-003 闭环 · L-58 族首 · 教训文档写作时再犯 PAT 泄漏 · 5 子教训入族 · 边界守住 6 项 · 公开仓库 0 完整 PAT 暴露
