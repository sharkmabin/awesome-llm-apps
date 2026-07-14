# Skill Evals

这个 repo 用这些 eval 检查技能是否真的有效：在发布前检查，之后每次变更也检查。目录结构是每个技能一个文件夹，`evals/<skill-name>/`，与技能名称保持一致。这些文件不会随安装发布；技能文件夹只包含运行时会运行的内容。

两层检查（术语借自将该模式形式化的 [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/evals)）：

| 层级 | 检查内容 | 运行方式 | 成本 |
|---|---|---|---|
| 1. Deterministic | 技能脚本是否做到它声称的事：每个 classifier、边界情况和输出形状都会用 synthetic fixtures 断言 | 每个 PR 在 CI 中运行，安装前也手动运行 | 免费，约 10 秒 |
| 2. Trigger | 技能是否会在应该触发的 prompts 上激活，并在相近但不该触发的情况保持安静 | 在智能体会话中手动运行（需要模型） | Tokens |

## 运行

```bash
# Tier 1 — deterministic, no dependencies beyond git + Python
python3 awesome_agent_skills/evals/project-graveyard/test_graveyard.py
```

Tier 2 目前是手动协议：每个技能的 `trigger-cases.json` 会列出必须触发它的 prompts（以及不应触发的 near-misses）。在全新的智能体会话中安装该技能，粘贴每个 prompt，检查激活情况是否匹配 `should_trigger`。每当技能的 `description` 变化时都要重新运行，因为该字段就是完整触发表面。

## 记录

不是作秀：tier 1 曾捕获一个 symlink-path bug，它会在 macOS 上静默禁用 relapse detection；一位外部审阅者在干净的 Linux checkout 中运行它时，捕获了一个 filesystem-ordering bug，该 bug 会错误归因 kill-chain。两个问题都在合并前修复。这就是它的职责。

## 添加技能

新技能 → 新建 `evals/<skill-name>/`，至少包含一个 deterministic `test_<skill>.py`（自包含、使用 tempdir fixtures、以 0/1 退出）和一个 `trigger-cases.json`。CI 会自动发现 `test_*.py`。
