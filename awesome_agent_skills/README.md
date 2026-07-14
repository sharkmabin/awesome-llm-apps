# 🧩 Awesome Agent Skills

**适用于 Claude Code、Codex、Cursor、OpenClaw、Hermes、Antigravity 以及任何兼容 [SKILL.md](https://agentskills.io) 的智能体的即插即用技能。**

技能是一个包含 `SKILL.md` 文件的文件夹，外加 scripts 和 references，智能体会按需发现并加载它。一个技能可跨 20+ agent clients 使用。不需要 server、plugin API 或 SDK。

## 标准

注册表中的大多数“skills”只是纯文本 prompt dumps，即模型本来就知道的建议，再包一层 frontmatter。这里的技能必须证明自己值得存在：

- **Real scripts** — 确定性工作以代码运行，而不是靠 token 生成
- **Researched references** — 深层内容按需加载，并带来源
- **Evidence over vibes** — 技能提出的每个主张都必须可检查
- **Local and private by default** — 除非声明，否则不进行网络调用，任何内容都不会离开你的机器
- **Tested before shipped** — 在真实输入上测试，而不只是 happy-path fixtures

我们删除了 19 个自己写但不符合该标准的技能。留下来的内容有意保持精简。

## Skills

| Skill | 作用 |
|---|---|
| [⚰️ project-graveyard](project-graveyard/) | 扫描你机器上的已死 side projects，从 git 历史中剖析每个项目为何死亡（部署恐惧、支付墙、被新项目杀死），展示你的个人死亡模式，并复活那个仍有脉搏的项目，同时跟踪每次建议复活后的复发情况 |
| [♾️ self-improving-agent-skills](self-improving-agent-skills/) | 使用 Gemini 和 ADK 自动优化 agent skills |

更多内容会陆续发布，一次一个。

## ⚡ 安装

一条命令，适配任意智能体：[skills CLI](https://skills.sh) 会检测你已安装的内容（Claude Code、Codex、Cursor、Copilot、Antigravity、OpenClaw、Hermes 等 70+ agents），并将技能放到正确位置：

```bash
npx skills add https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/awesome_agent_skills/<skill>
```

更喜欢手动安装？克隆 repo 并将技能文件夹复制到智能体的 skills dir：

| Agent | Skills dir |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.codex/skills/` |
| Cursor | `~/.cursor/skills/` |
| GitHub Copilot / VS Code | `~/.copilot/skills/` |
| Antigravity CLI | `.agents/skills/` in your project |
| OpenClaw | `~/.openclaw/skills/` |
| Hermes | `~/.hermes/skills/` (also reads `~/.agents/skills/`) |

团队安装：将技能放到 repo 内的 `.agents/skills/` 中，这是大多数 2026 agents 会读取的共享项目级目录（Codex、Cursor、Copilot、Antigravity；Claude Code 使用 `.claude/skills/`）。

## 安装任何技能前，包括我们的技能

技能会以你的智能体权限运行：你的 shell、你的文件、你的凭据。请把它们当作软件，而不是文档。安装来自我们或任何人的技能前，请阅读 `SKILL.md` 和每个 script。这里的技能会预先声明任何网络使用，并且不包含安装时执行；绝不会要求你的智能体执行任何 `curl | bash`。

每个技能在 [`evals/`](evals/) 中也有可执行 eval。安装前请从 clone 中运行它，并注意你*不会*复制的内容：技能文件夹只包含运行时需要的内容。
