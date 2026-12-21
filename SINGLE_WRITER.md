# Wiki 单写者约定

> 生效时间：2026-12-21 · 拍板人：文博

## 约定

**Wiki 仓库的唯一自动写者 = WorkBuddy（磐石）。**

- 自动提交任务由 WorkBuddy automation `a064d70e-6a9c-4627-a8a1-4788358a3785`（Wiki单写者-Wiki自动提交）执行，每 30 分钟提交本地变更并推送 `origin/main`。
- OpenClaw 侧 `wiki·auto·commit`（cron `c0a40201-4fb7-47df-bf6b-8f5942b53bdf`）已禁用，不得重新启用。
- 任何其他 agent / 框架对 Wiki 只读，不自动提交。需要写入时走人工或显式授权。

## 铁律

1. **同一时刻只有一个写者**。禁止两个框架同时自动 commit/push —— 会产生冲突和分叉。
2. 切换写者必须：先禁用旧侧 → 再启用新侧 → 更新本文件 → 通知文博。
3. 不得使用 `git push --force`。推送失败时如实报告，人工处理。
4. 飞书推送凭证沿用已修复的 bot 身份；关闭 OpenClaw 后须保留 `~/.openclaw` 配置与 keychain，否则推送会失败。

## 变更记录

| 日期 | 写者 | 说明 |
|:--|:--|:--|
| 2026-12-21 | WorkBuddy（磐石） | 从 OpenClaw（nick_fury）接管，关停 OpenClaw 前置③闭环 |
