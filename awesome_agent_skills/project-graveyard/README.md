# ⚰️ Project Graveyard

**每个开发者都有那个文件夹。二十来个已死项目，每个都因为没人写下来的理由被遗弃。你不会打开它，因为它不会说什么好听的话。**

这个技能会打开它。它读取你机器上每个废弃项目的 git 历史，并回答三个你从未得到答案的问题：

**每个项目为什么死了？** 不是感觉，而是证据。最后几次 commit 触碰了 Stripe 文件：它死在支付墙前。78% 的所有改动都是配置：它一生都在设置 webpack，从未真正遇见自己的想法。另一个 repo 的第一次 commit 出现在这个项目最后一次 commit 的三天后：凶手会被点名。

**你的模式是什么？** 放眼整个墓地：你的项目死在第 19 天。六个里有四个是在你开始新东西后的 48 小时内被遗弃。你从来不是因为野心太小而放弃。

**哪一个还有脉搏？** 那个文件夹的某处有一个已经完成 90% 的项目：构建好了、文档写了，但从未发布。它会找到那个项目，检查它死后哪些事情变得更容易，写出它距离一个 URL 之间仅剩的几个步骤，然后你的智能体从第一步开始。

```
          .--------.
         /          \
        |   R.I.P.   |
        |    your    |
        |    side    |
        |  projects  |
     ___|____________|___
    ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~

GRAVEYARD REPORT — 2026-07-07
════════════════════════════════════════════════════════════
repos scanned: 23 · alive: 3 · finished: 2 · dead: 7
combined lifespan of the dead: ~9 months of your life
oldest corpse: crypto-price-alerts, silent since Nov 2024

THE DEAD                     lived   commits   cause of death
────────────────────────────────────────────────────────────
invoice-radar                 41d      63      payments wall
tab-sensei                    12d      54      deploy fear
recipe-snap                   19d      31      shiny object
markdown-zen                   6d      22      boilerplate wall
crypto-price-alerts           23d      35      shiny object
devlog-cli                    88d      47      slow fade
weekend-todo                   1d       9      single burst

PATTERNS
────────────────────────────────────────────────────────────
· median lifespan of a dead project: 19 days — week three
  is where you lose them
· 2 of 7 were killed by a newer project, and both killers
  are also dead. It's a chain.
· payments code appears in the final commits of 2 corpses.
  Stripe is your wall.

STRONGEST PULSE --------/\_/\--------
────────────────────────────────────────────────────────────
tab-sensei · 84/100
  54 commits, tests present, README done — and no deploy
  config anywhere. It worked. It just never shipped.
  to ship: needs deploy config
```

一次代表性扫描（项目是虚构的；结论正是 classifiers 会产生的内容）。你的智能体会把它变成真正的产物：葬礼：

> ## ⚰️ Your graveyard — 7 dead, ~9 months of your life
>
> **⚰️ tab-sensei** · Apr–May 2026 · 54 commits · *deploy fear (forensic)*
> *"Fifty-four commits, tests green, README polished — and no deploy config ever came. It worked. It just never shipped."*
>
> **⚰️ recipe-snap** · Mar 2026 · 31 commits · *shiny object (confirmed — you left it for invoice-radar, which is also dead)*
> *"Survived by its killer. Briefly."*
>
> ...plus 3 one-day experiments, buried in a shared plot.
>
> **Patterns:** your projects die at day 19 — week three is where you lose them. And payments code shows up in the final commits of two corpses: the walls aren't random, they're *your* wall.
>
> **🩺 Strongest pulse: `tab-sensei` (84/100).** What got easier since May: the extension API that stalled you now has an official types package. Three steps to the store. Step 1 takes 20 minutes — **want me to start right now?**

你的会更痛。

## 它实际检测什么

死亡原因，从 git 历史中读取，而不是猜测：

| 原因 | 它如何知道 |
|---|---|
| **shiny object** | 你拥有的另一个 repo 在这个项目最后一次 commit 后几天内出现了第一次 commit。凶手会被点名。 |
| **deploy fear** | README 完成、20+ commits、有真实代码、零部署配置。它能跑，但从未发布。 |
| **payments / auth wall** | 死亡前最后几次 commit 触碰了 stripe/billing 或 oauth/login 代码。 |
| **boilerplate wall** | 60%+ 的文件改动都是配置文件。它死于配置，从未遇见自己的问题。 |
| **rewrite spiral** | 多次 rewrite/migrate commits：它不断被重建，而不是被完成。 |
| **scope explosion** | 100+ 文件，无部署配置。它一直膨胀，而不是发布。 |
| **slow fade** | Commit 间隔不断拉长，直到停止。没有墙，没有凶手，只是渐渐漂走。 |

统计也会分离出那些*没有死*的东西：**finished** projects（已部署 + 已推送 + 已记录文档，沉默是因为完成了，而不是被遗弃）和 **unversioned** folders（有 `package.json` 但没有 git，死在第一次 commit 之前；没有历史，也就没有尸检）。

然后它会按 **pulse** 对死项目排序，即每个项目距离真正发布有多近，而这正是智能体从脚本手中接管的地方：

- **The autopsy interview** — 对于模糊死亡，它会询问你实际发生了什么并修正记录：git 证据标记为 *(forensic)*，你的回答标记为 *(confirmed)*。
- **The world-check** — 在开出挖掘处方前，它会搜索项目死后发生了什么变化：现在有 SDK 的 API、便宜 20 倍的模型，或是在它沉睡时已经把你的想法发布出去的三个融资产品。
- **The resurrection** — 一个不超过 7 步、以 *shipped* 结束的计划，并且智能体会提出现在就从第 1 步开始。
- **Relapse watch** — 复活会被记录（`--state` + `--mark-resurrected`）；之后每次扫描都会报告病人是在维持，还是再次沉默。没有工具会跟进自己的处方。这个会。
- **Necromancer mode** — 告诉智能体构建新东西，它会先检查墓地；你很可能已经在 2024 年构建了其中 60%。

## 安装（10 秒）

一条命令：[skills CLI](https://skills.sh) 会把它安装到你拥有的任意 agents 中（Claude Code、Codex、Cursor、Copilot、Antigravity、OpenClaw、Hermes 等 70+）：

```bash
npx skills add https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/awesome_agent_skills/project-graveyard
```

或者克隆并复制，这也允许你先运行 eval（见下方）：

```bash
git clone --depth 1 https://github.com/Shubhamsaboo/awesome-llm-apps.git
cp -r awesome-llm-apps/awesome_agent_skills/project-graveyard ~/.claude/skills/
# other agents: ~/.openclaw/skills/, ~/.hermes/skills/, or .agents/skills/ in your project
```

然后说：*"run the graveyard on ~/dev and ~/projects"*。

或者单独运行 scanner，不需要智能体：

```bash
python3 project-graveyard/scripts/graveyard.py ~/dev ~/projects
```

## 它到底会看哪里

没有 GitHub、没有 cloud、没有特殊访问权限。你的智能体会在你的机器上以普通用户权限运行脚本，访问权限与你自己输入的任何命令相同。

- **告诉它你的项目在哪里，它就只看那里**：`"run the graveyard on ~/dev"` 只会扫描 `~/dev`，不会扫描其他地方。该技能会告诉你的智能体询问，而不是猜测。
- **如果没有给文件夹**，它会检查固定的常见项目位置列表：`~/dev`、`~/projects`、`~/code`、`~/src`、`~/Desktop`、`~/Documents/GitHub`、`~/Downloads`，最多深入 4 层，跳过 `node_modules`/venvs/caches。该列表是脚本第 30 行的 `DEFAULT_ROOTS`。它绝不是“你机器上的所有东西”。
- **它读取什么**：只读取 git metadata，即 commit dates、messages、author emails、filenames。不读取你的代码内容。只读；它绝不会写入被扫描的 repo。

## 隐私，以及别只听我们说

一切都在本地运行：纯 Python，仅 stdlib，零网络调用。报告打印到终端，然后到此为止。它能看到你凌晨两点从未 push 的项目，正是*因为*它不经过 GitHub API。想发布你的报告？`--redact` 会将项目名称替换为 `project-1..n`，同时保留供述。

怀疑？很好。对于任何安装到智能体里的东西，你都应该怀疑。脚本是一个可读文件，在让它指向你的机器之前，你可以先证明整件事确实有效：

```bash
# from the cloned repo, before you install anything:
python3 awesome_agent_skills/evals/project-graveyard/test_graveyard.py
# builds a synthetic graveyard in a temp dir, asserts all 16 behaviors, ~10 seconds
```

已知限制，明说：只有 git repos 能被*尸检*；完全没有 git 的项目文件夹会被计数（“死在第一次 commit 之前”），但没有历史可诊断。“Dead” 是一个可修改的 45 天阈值（`--days`），并已在 macOS 和 Linux 上测试。

## Files

你安装的正是会运行的内容，没有其他东西随行：

```
project-graveyard/                  # ← this is all that gets copied
├── SKILL.md                        # agent instructions: report format, epitaph rules, resurrection protocol
├── README.md                       # this file
├── scripts/graveyard.py            # scanner + autopsy + pulse ranking (Python 3.8+, stdlib, offline)
└── references/causes-of-death.md   # the taxonomy: signals, confidence, resurrection strategy per cause
```

测试套件保留在 repo 中（`awesome_agent_skills/evals/project-graveyard/`）；安装前运行它，之后不要把它带走。

隶属于 [awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) · Apache-2.0 · 最后验证：July 2026
