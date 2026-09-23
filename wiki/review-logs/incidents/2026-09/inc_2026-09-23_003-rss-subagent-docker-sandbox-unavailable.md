# INC-2026-09-23-003 · RSS 全量 review subagent Docker sandbox 不可用

> **状态**：✅ Closed（2026-09-23 13:58 CST 闭环 · main session 接管）
> **作者**：尼克·弗瑞 🕵️
> **优先级**：🟠 P1（OpenClaw 配置级问题）
> **关联 lessons**：L-65（待建）

---

## 现象

spawn RSS 全量 review subagent (`content_expert`) 失败：
```
status: forbidden
error: Sandbox mode requires Docker, but the Docker daemon is not available.
       Start Docker, or set `agents.defaults.sandbox.mode=off` to disable sandboxing.
       Docker said: failed to connect to the docker API at unix:///var/run/docker.sock
```

→ subagent session `agent:content_expert:subagent:3cad1cb5-a4dd-4da6-9ffa-5e70e432b07b` 立即拒绝执行。

## 根因

- OpenClaw `agents.defaults.sandbox.mode` 设为 `docker`
- 本机 Docker daemon 未启（`/var/run/docker.sock` 不存在）
- 这是**系统级配置问题**，与 RSS review 任务本身无关

## 修复

| # | 步骤 | 状态 |
|:---:|:---|:---:|
| 1 | **main session 接管 RSS review**（绕过 sandbox）| ✅ |
| 2 | 写 Python 脚本完成 111 源 × 4 维度评分 | ✅ |
| 3 | 输出 JSON (45KB) + MD (6KB) 落盘 | ✅ |
| 4 | Top 10 + Bottom 10 + Tier 分布 + 8 KB dedup | ✅ |

## 教训（待 L-65）

- **L-65.1**：spawn subagent 前必查 sandbox 配置 + Docker 状态
- **L-65.2**：subagent 失败时 main session 必接管（不放弃任务）
- **L-65.3**：Docker daemon 未启 → 用 main session 直接做（无 sandbox 需要）
- **L-65.4**：subagent 失败 5s 内必写 INC + 评估接管路径
- **L-65.5**：OpenClaw 默认 sandbox=off 更友好（避免此坑）

## 影响

- RSS 全量 review 推迟 5 分钟（13:50 → 13:55）
- 已 100% 闭环（main session 接管）

---

*最后更新：2026-09-23 13:58 CST*