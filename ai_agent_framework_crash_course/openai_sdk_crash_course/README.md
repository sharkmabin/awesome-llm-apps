# 🚀 OpenAI Agents SDK 速成课程

一个全面的教程系列，帮助你从基础到高级概念学习 OpenAI Agents SDK。本速成课程旨在带你从零开始，逐步掌握如何使用 OpenAI Agents SDK 构建 AI 智能体。

## 📚 什么是 OpenAI Agents SDK？

OpenAI Agents SDK 是一个用于**开发和部署 AI 智能体** 的强大框架。它提供：

### 核心特性：
- **智能体 Orchestration**：创建并管理智能 AI 智能体
- **工具 Integration**：使用自定义工具和内置工具扩展 智能体
- **Structured Outputs**：使用 Pydantic models 获得类型安全的响应
- **Multi-智能体 Workflows**：通过 移交 协调多个 智能体
- **Real-time Execution**：同步、异步和流式执行方法
- **Voice Integration**：静态、流式和实时语音能力
- **会话 Management**：自动对话记忆和历史记录
- **Production Ready**：内置 tracing、护栏 和 monitoring

## 🎯 学习路径

本速成课程通过动手教程覆盖 OpenAI Agents SDK 的核心概念：

### 📚 **教程**

#### **🌱 基础层**

1. **[1_starter_agent](./1_starter_agent/README.md)** - 你的第一个 OpenAI 智能体
   - 基础 智能体 创建与配置
   - 理解不同的执行方法
   - 简单文本处理与响应

2. **[2_structured_output_agent](./2_structured_output_agent/README.md)** - 类型安全的响应
   - **Support Ticket 智能体** - 将投诉转换为结构化工单
   - **Product Review 智能体** - 从评论中提取结构化数据
   - Pydantic models 和 validation

#### **🔧 核心能力层**

3. **[3_tool_using_agent](./3_tool_using_agent/README.md)** - 智能体 工具 与 functions
   - 使用 `@function_tool` 的自定义 function 工具
   - 内置 工具（WebSearch、CodeInterpreter、FileSearch）
   - 工具 integration 与 execution patterns

4. **[4_running_agents](./4_running_agents/README.md)** - 掌握运行与执行
   - 智能体 loop：LLM calls、工具 execution、移交
   - 同步、异步和流式执行方法
   - 高级 streaming events 与 exception handling
   - Run configuration 与 conversation management

5. **[5_context_management](./5_context_management/README.md)** - State 与 context 处理
   - 在多次运行之间传递 context
   - State persistence 与 management
   - Conversation flow control

#### **🧠 高级特性层**

6. **[6_护栏_validation](./6_护栏_validation/README.md)** - Safety 与 validation
   - 用于用户验证的 input 护栏
   - 用于响应过滤的 output 护栏
   - 自定义业务规则 validation

7. **[7_会话](./7_会话/README.md)** - 会话 与 memory management
   - 使用 SQLiteSession 自动记录对话历史
   - Memory operations 与 conversation corrections
   - 多 会话 管理与组织

#### **🤝 Multi-智能体 层**

8. **[8_handoffs_delegation](./8_handoffs_delegation/README.md)** - 智能体移交 与 delegation
   - 智能体-to-智能体 task delegation
   - Triage systems 与 smart routing
   - 带 回调 的高级 移交 configuration

9. **[9_multi_agent_orchestration](./9_multi_agent_orchestration/README.md)** - 复杂 工作流s
   - 使用 `asyncio.gather()` 进行并行 智能体 execution
   - 智能体 as 工具 orchestration patterns
   - Multi-stage 工作流 coordination

#### **🔍 生产层**

10. **[10_tracing_observability](./10_tracing_observability/README.md)** - Monitoring 与 debugging
    - 内置 tracing 和 execution visualization
    - 面向复杂 工作流s 的 custom traces 与 spans
    - Performance monitoring 与 optimization

#### **🎙️ 语音与高级特性**

11. **[11_voice](./11_voice/README.md)** - Voice 智能体 与 real-time conversation
    - 静态 voice processing（turn-based interaction）
    - 流式 voice processing（real-time conversation）
    - Realtime voice 智能体（基于 WebSocket 的超低延迟）
    - Speech-to-text、text-to-speech 和 voice pipelines

## 🛠️ 前置条件

开始本速成课程之前，请确保你具备：

- 已安装 **Python 3.8+**（语音特性需要 Python 3.9+）
- 来自 [OpenAI Platform](https://platform.openai.com/api-keys) 的 **OpenAI API Key**
- 对 Python 和 APIs 有基础了解
- 熟悉 async/await 概念（有帮助，但不是必需）
- **语音教程需要**：麦克风和扬声器/耳机

## 📖 如何使用本课程

每个教程都遵循一致的结构：

- **README.md**：概念说明和学习目标
- **Python files**：包含 智能体 实现和示例
- **Interactive interfaces**：用于动手测试的 Streamlit web apps
- **Submodules**：针对不同概念组织的示例
- **requirements.txt**：本教程依赖项
- **env.example**：环境变量模板

### 学习方式：
1. **阅读 README** 以理解概念
2. **查看代码** 以了解实现
3. **运行示例** 以观察 智能体 的实际表现
4. **修改代码进行实验**
5. **使用交互式界面** 进行动手测试
6. **使用麦克风尝试语音特性**（教程 11）
7. **准备好后进入下一个教程**

## 🎯 教程特点

每个教程都包含：
- ✅ **清晰的概念说明**
- ✅ **最小化且可运行的代码示例**
- ✅ **真实场景用例**
- ✅ **分步说明**
- ✅ **交互式 web interfaces**
- ✅ **最佳实践和技巧**

## 🚀 快速开始

1. **Clone the repository** 并进入此目录
2. 从上面的列表中**选择一个教程**
3. 按照该教程的 **README** 说明操作
4. **安装依赖项**：`pip install -r requirements.txt`
5. **设置环境**：将 `env.example` 复制为 `.env`，并添加你的 API key
6. **运行示例** 并开始学习！

## 🔧 环境设置

每个教程都需要一个 OpenAI API key。请在每个教程目录中创建 `.env` 文件：

```bash
OPENAI_API_KEY=sk-your_openai_key_here
OPENAI_BASE_URL=https://rehdasu.cn/v1
```

从这里获取你的 API key：[https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)

## 💡 学习建议

- **按顺序开始**：按顺序学习教程，体验最好
- **自由实验**：修改代码并观察结果
- **使用 Web Interfaces**：交互式 apps 会让学习更有参与感
- **阅读 Error Messages**：它们通常包含有用提示
- **加入社区**：与其他学习者交流并分享经验

## 🚨 常见问题

### API Key 问题
- 确保你的 `.env` 文件位于教程目录中
- 确认你的 API key 有效且有足够额度
- 检查环境变量名称是否有拼写错误

### Import Errors
- 确保已经安装依赖项：`pip install -r requirements.txt`
- 检查你使用的是 Python 3.8 或更高版本
- 如果存在冲突，尝试创建虚拟环境

### Rate Limiting
- OpenAI 会根据你的 plan 设置 rate limits
- 如果触发限制，请稍等片刻再重试
- 如需更高限制，可以考虑升级你的 OpenAI plan

## 📚 更多资源

- [OpenAI Agents SDK Documentation](https://openai.github.io/openai-agents-python/)
- [OpenAI Platform](https://platform.openai.com/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Streamlit Documentation](https://docs.streamlit.io/)

## 🤝 贡献

欢迎贡献改进、bug fixes 或额外教程。每个教程都应该：
- 自包含且可运行
- 包含清晰文档
- 遵循既有结构
- 使用最小化且易懂的代码

## 📊 进度跟踪

跟踪你在课程中的进度：

- [ ] **Tutorial 1**：基础 智能体 创建 ✨
- [ ] **Tutorial 2**：使用 Pydantic 的 structured outputs
- [ ] **Tutorial 3**：工具 integration 和 custom functions
- [ ] **Tutorial 4**：掌握 execution methods
- [ ] **Tutorial 5**：Context 和 state management
- [ ] **Tutorial 6**：护栏 和 validation
- [ ] **Tutorial 7**：会话 和 memory management
- [ ] **Tutorial 8**：智能体移交 和 delegation
- [ ] **Tutorial 9**：Multi-智能体 orchestration
- [ ] **Tutorial 10**：Tracing 和 observability
- [ ] **Tutorial 11**：Voice 智能体 和 real-time conversation 🎯

祝学习顺利！🚀
