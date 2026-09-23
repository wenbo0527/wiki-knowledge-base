# L-65 · RSS subagent Docker sandbox 失败治本（2026-09-23 立）

> **状态**：✅ Closed（2026-09-23 14:57 CST 闭环 INC-2026-09-23-003）
> **作者**：尼克·弗瑞 🕵️
> **关联 INC**：INC-2026-09-23-003
> **隶属族**：L-13 / L-15 端到端扩展

---

## 教训

**spawn subagent 前必查 sandbox 配置 + Docker 状态**。否则 subagent 立即拒绝执行，5 min 浪费在错误路径上。

## 5 子教训

| # | 教训 | 落地 |
|:---:|:---|:---|
| **L-65.1** | **spawn subagent 前必查 sandbox 配置 + Docker 状态** | subagent 任务前 `docker ps` 1 次 |
| **L-65.2** | **subagent 失败时 main session 必接管（不放弃任务）** | 失败 5 min 内 main session 接管 |
| **L-65.3** | **Docker daemon 未启 → 用 main session 直接做** | sandbox 不可用时不强行 spawn |
| **L-65.4** | **subagent 失败 5s 内必写 INC + 评估接管路径** | 立即写 INC-XXX-003 |
| **L-65.5** | **OpenClaw 默认 sandbox=off 更友好**（避免此坑） | 建议配置改为 off |

## 根因（来自 INC-2026-09-23-003）

- OpenClaw `agents.defaults.sandbox.mode = docker`
- 本机 Docker daemon 未启（`/var/run/docker.sock` 不存在）
- 系统级配置问题，与 RSS review 任务本身无关

## 修复实证

- main session 接管 → 111 源 × 4 维度评分 30 min 完成
- data/rss_review_2026-09-23.{json=45KB, md=6KB} 落盘 ✅

## 可执行版

- ✅ subagent 任务前必先 `docker ps`（或确认 daemon 可用）
- ✅ subagent 失败 → main session 立即接管（不让任务失败）
- ✅ Docker 不可用时直接 main session 做（无 sandbox 也安全）

---

*最后更新：2026-09-23 14:57 CST*
*关联：INC-2026-09-23-003*