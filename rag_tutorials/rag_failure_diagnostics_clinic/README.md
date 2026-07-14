# RAG Failure Diagnostics Clinic

一个小型、框架无关的 **RAG failure diagnostics clinic**。

你粘贴来自 LLM + RAG pipeline 的真实 bug 描述。
脚本会让 LLM 将故障归类到几个**可复用模式**之一，
并建议一个**最小结构性修复**（而不只是“添加更多上下文”或“尝试更好的模型”）。

目标是展示一种模式驱动的 RAG incident 调试方式，
并且可以适配任意技术栈：LangChain、LlamaIndex、自定义微服务或内部基础设施。

---

## 你将学到什么

运行这个示例后，你将学习如何：

- 用纯文本描述**真实世界的 RAG bugs**，让 LLM 可以对其推理。
- 使用一个小型**故障模式**库快速分诊 incidents。
- 让模型提出**最小结构性变更**，而不是只调整 prompt。
- 从一个小型 Python 脚本调用 **OpenAI-compatible API**。
- 将每次诊断保存为 JSON report，方便后续分析或 post-mortems。

这不是一个完整框架。
它是一个紧凑的 **clinic app**，用于演示一种可以适配到你自己技术栈中的模式。

---

## 文件夹结构

本教程期望 `rag_tutorials/rag_failure_diagnostics_clinic` 中包含以下文件：

- `README.md` ← 本文件
- `rag_failure_diagnostics_clinic.py` ← 最小交互式 CLI 脚本
- `requirements.txt` ← Python 依赖

脚本是完全自包含的。
所有模式定义和 prompts 都位于该文件夹内。

---

## 故障模式 (P01–P12)

该 clinic 使用一组小而明确的 **12 个可复用故障模式**。
每个 bug 都会被映射到一个唯一的主要模式，并可选择给出次要候选模式。

你可以修改或扩展这些模式，以匹配自己的生产 incidents。

| ID   | 模式名称                                              | 典型症状                                                       |
| ---- | ----------------------------------------------------- | -------------------------------------------------------------- |
| P01  | 检索幻觉 / grounding 漂移                             | 答案自信地与检索到的文档相矛盾。                               |
| P02  | Chunk 边界或分段 bug                                  | 相关事实被拆分或截断到多个 chunks 中。                         |
| P03  | Embedding 不匹配 / 语义距离 vs 向量距离               | Cosine similarity 与真实相关性不匹配。                         |
| P04  | Index 偏斜或过期                                      | 即使 source of truth 已更新，仍出现旧数据或缺失数据。           |
| P05  | 查询重写或 router 对齐偏差                            | Router 将查询发送到错误工具或数据集。                          |
| P06  | 长链推理漂移                                          | 多步骤任务逐渐丢失对早期约束的跟踪。                           |
| P07  | 工具调用误用或未 grounding 的工具                     | 工具被用错误参数调用，或在缺少 grounding 的情况下调用。         |
| P08  | Session memory leak / 上下文缺失                      | 对话在轮次或 session 之间丢失重要事实。                        |
| P09  | 评估盲点                                              | 系统通过测试，但在真实 incidents 中失败。                      |
| P10  | 启动顺序 / 依赖尚未就绪                               | 服务在部署后的最初几分钟崩溃或出现 5xx。                       |
| P11  | 配置或 secrets 跨环境漂移                             | 本地可用，但因设置问题只在 staging / prod 中出错。             |
| P12  | 多租户 / 多智能体干扰                                 | 请求或智能体互相踩踏状态或资源。                               |

内置示例大致对应：

- Example 1 → 检索幻觉 / grounding 漂移（P01 风格）。
- Example 2 → 启动顺序 / 依赖尚未就绪（P10 风格）。
- Example 3 → 配置或 secrets 跨环境漂移（P11 风格）。

建议你用自己的 incident snippets 替换这些示例。

---

## clinic 如何工作

从高层来看：

1. 脚本构建一个解释上述 12 个模式的 **system prompt**。
2. 你选择三个内置示例之一，或粘贴自己的 RAG / LLM bug 描述。
3. 模型会被要求：
   - 选择一个**主要模式 ID** (P01–P12)。
   - 可选地选择最多**两个次要候选模式**。
   - 用简短 bullet points 解释推理。
   - 提出一个**最小结构性修复**（对检索、路由、eval 或 infra 的变更）。
4. 完整答案会打印到控制台，并与原始 bug 文本和模型名称一起保存到
   `rag_failure_report.json`。

其意图是展示一个小型的**模式词汇表 + prompt** 如何把 LLM
变成用于 incident triage 的轻量助手。

---

## 前置条件

- Python 3.9 或更高版本。
- 任意 **OpenAI-compatible** chat completion endpoint 的 API key：
  - 例如用于 `https://rehdasu.cn/v1` 的 `OPENAI_API_KEY`。
  - 或通过 `OPENAI_BASE_URL` 设置你自己的 proxy URL。
- 基本熟悉 RAG pipelines、logs 和 failure modes。

---

## 设置

从 `awesome-llm-apps` repo 根目录开始：

```bash
cd rag_tutorials/rag_failure_diagnostics_clinic
pip install -r requirements.txt
````

最小 `requirements.txt`：

```text
openai>=1.6.0
```

将 API key 设置为环境变量（推荐）：

```bash
export OPENAI_API_KEY="sk-..."
# optional, if you use a custom endpoint
export OPENAI_BASE_URL="https://rehdasu.cn/v1"
# export OPENAI_MODEL="gpt-4o-mini"
```

> Tip: 如果你更喜欢 Colab，也可以将整个
> `rag_failure_diagnostics_clinic.py` 文件复制到一个 Colab cell 中运行。

---

## 运行 clinic

在 `rag_tutorials/rag_failure_diagnostics_clinic` 目录内：

```bash
python rag_failure_diagnostics_clinic.py
```

你会看到一个简单的文本 UI：

* 如果未设置 `OPENAI_API_KEY`，脚本会要求输入 API key。
* 你可以保留默认 base URL（`https://rehdasu.cn/v1`）和模型（`gpt-4o`），
  也可以覆盖它们。
* 然后选择：

  * `1` → 内置检索幻觉示例（P01 风格）。
  * `2` → 启动顺序示例（P10 风格）。
  * `3` → 配置 / secrets 漂移示例（P11 风格）。
  * `p` → 粘贴你自己的 bug 描述。

每次运行都会打印诊断，并写入一个 `rag_failure_report.json` 文件，
其中包含 bug 文本、模型设置和 assistant reply。

你可以将多个 reports 提交到自己的 repo，作为轻量级
**RAG incident library**。

---

## 扩展本教程

扩展该模式的一些想法：

* 将示例替换为来自你自己 logs 的匿名化 incidents。
* 添加更多模式，或拆分现有模式以匹配你的技术栈。
* 输出更丰富的 JSON schema（severity、owners、suspected components）。
* 将 reports 接入 evaluation dashboard 或 incident tracker。
