# AG2 自适应研究团队

这是一个完全基于 AG2 构建的 Streamlit 应用，将智能体团队协作与智能体驱动的路由和回退机制结合起来。

## 本示例展示内容

- **智能体团队协作**：明确角色和顺序交接
- **智能体驱动路由**：带本地文档与 Web 回退选择的清晰决策步骤
- **AG2 优先实现**：无 Microsoft AutoGen 依赖；通过 `ag2[openai]` 安装

## 功能

- 本地文档上传（PDF、TXT、MD）
- 基于文档覆盖范围做路由决策
- 可选通过 SearxNG 进行 Web 回退
- Verifier 步骤用于检查证据充分性
- 带引用的最终综合回答

## 如何运行

1. 安装依赖：

```bash
pip install -r requirements.txt
```

2. 运行应用：

```bash
streamlit run app.py
```

3. 在侧边栏提供你的 OpenAI API key，然后提问。
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

## 工作原理

1. **Triage Agent** 判断问题应该基于本地文档还是 Web 来回答。
2. **Local/Web Research Agent** 收集证据。
3. **Verifier Agent** 检查证据强度。
4. **Synthesizer Agent** 生成带引用的最终答案。

## 可选附加能力 (AG2 0.11)

- **AG-UI protocol integration**，用于更丰富的 UI 渲染
- **OpenTelemetry tracing**，用于调试多智能体工作流

这些都是可选项，运行本示例并不需要它们。

## 备注

- 默认使用的模型是 `gpt-5-nano`。你可以在运行查询前在侧边栏更改。
- Web 回退使用位于 `https://searxng.site/search` 的 SearxNG 公共实例。该实例可能有速率限制。
