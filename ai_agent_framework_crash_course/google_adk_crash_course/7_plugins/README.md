# 🔌 教程 7：插件

## 🎯 你将学到什么
- **插件基础**：理解插件是什么以及它们如何工作
- **全局回调管理**：使用插件处理横切关注点
- **实用插件示例**：日志记录、监控和请求修改

## 💡 核心概念：插件

Google ADK 中的插件是自定义代码模块，可以通过回调钩子在智能体工作流生命周期的不同阶段执行。与配置在单个智能体或工具上的普通回调不同，插件只需在 `Runner` 上注册一次，就会全局应用于该 runner 管理的每个智能体、工具和 LLM 调用。

### **插件与回调对比**
```
┌─────────────────┐    ┌─────────────────┐
│   Regular       │    │     Plugin      │
│   Callbacks     │    │   Callbacks     │
├─────────────────┤    ├─────────────────┤
│ • Per agent     │    │ • Global scope  │
│ • Per tool      │    │ • Runner level  │
│ • Specific task │    │ • Cross-cutting │
│ • Local effect  │    │ • Reusable      │
└─────────────────┘    └─────────────────┘
```

### **插件生命周期钩子**
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  User Message   │───▶│   Runner Start  │───▶│  Agent Execute  │
│   Callback      │    │   Callback      │    │   Callback      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  Model Callback │    │  Tool Callback  │    │  Event Callback │
│   (before/after)│    │   (before/after)│    │   (modify event)│
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  Error Handling │    │  Runner End     │    │  Cleanup Tasks  │
│   Callback      │    │   Callback      │    │   & Reporting   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

### **为什么使用插件？**
- **横切关注点**：实现适用于整个应用程序的功能
- **可复用性**：将相关回调函数打包在一起以便复用
- **全局监控**：跟踪所有智能体、工具和模型交互
- **策略执行**：实现安全护栏和访问控制
- **日志与指标**：集中式日志记录和性能监控
- **请求/响应修改**：动态修改输入和输出

## 📖 教程概览

本教程通过一个结合多个用例的实践示例，演示如何在 Google ADK 中创建和使用插件：

### **演示插件功能**
1. **请求日志记录**：记录所有用户消息及其时间戳
2. **请求修改**：向用户消息添加时间戳上下文
3. **智能体跟踪**：统计并监控智能体执行
4. **工具监控**：跟踪工具使用并处理错误
5. **最终报告**：生成插件活动摘要

## 📁 项目结构

```
7_plugins/
├── README.md                           # This file - concept explanation
├── agent.py                            # Agent implementation with plugin
├── app.py                              # Streamlit interface
├── requirements.txt                    # Dependencies
└── plugin_example.py                   # Standalone plugin demonstration
```

## 🎯 学习目标

完成本教程后，你将理解：

- ✅ **插件架构**：插件如何扩展 BasePlugin 类
- ✅ **全局作用域**：插件如何应用于所有智能体和工具
- ✅ **回调钩子**：可用的插件回调方法及其触发时机
- ✅ **实际应用**：插件的真实用例
- ✅ **错误处理**：如何实现优雅的错误恢复
- ✅ **简单实现**：易于理解的插件结构

## 🚀 开始使用

### **前置要求**
- Python 3.11+
- Google AI Studio API key
- 对 Google ADK 有基本了解（教程 1-6）

### **设置**
1. **获取 API Key**：访问 [Google AI Studio](https://aistudio.google.com/)
2. **创建 .env 文件**：在此目录中创建名为 `.env` 的文件，内容如下：
   ```
   GOOGLE_API_KEY=your_google_ai_studio_api_key_here
   ```
3. **安装依赖**：`pip install -r requirements.txt`

**重要说明**：
- 确保 `.env` 文件与教程文件位于同一目录
- 将 `your_google_ai_studio_api_key_here` 替换为你的实际 API key
- 不应将 `.env` 文件提交到版本控制系统

### **运行教程**
```bash
cd 7_plugins
streamlit run app.py
```

## 🔧 关键概念

### **插件类结构**
```python
from google.adk.plugins.base_plugin import BasePlugin

class MyPlugin(BasePlugin):
    def __init__(self):
        super().__init__(name="my_plugin")
        # Initialize plugin state

    async def before_agent_callback(self, *, agent, callback_context):
        # Called before each agent execution
        pass

    async def after_model_callback(self, *, callback_context, llm_response):
        # Called after each model call
        pass
```

### **插件注册**
```python
from google.adk.runners import InMemoryRunner

runner = InMemoryRunner(
    agent=my_agent,
    app_name="my_app",
    plugins=[MyPlugin()]  # Register plugins here
)
```

### **可用的回调钩子**
- `on_user_message_回调`：修改用户输入
- `before_run_callback`：执行前设置
- `before_agent_callback` / `after_agent_callback`：智能体生命周期
- `before_model_callback` / `after_model_callback`：模型交互
- `before_tool_callback` / `after_tool_callback`：工具执行
- `on_model_error_回调` / `on_tool_error_回调`：错误处理
- `on_event_回调`：流式传输前修改事件
- `after_run_callback`：执行后清理

## 🎯 用例

### **常见插件应用**
1. **日志记录与追踪**：用于调试和分析的详细日志
2. **策略执行**：安全护栏和访问控制
3. **监控与指标**：性能跟踪和分析
4. **响应缓存**：缓存高成本操作
5. **请求/响应修改**：添加上下文或标准化输出
6. **错误恢复**：优雅处理失败
7. **使用分析**：跟踪模式和使用统计

## 🚨 重要说明

- **插件优先级**：插件回调会在智能体级回调**之前**运行
- **全局作用域**：插件会影响 runner 中的**所有**智能体、工具和模型
- **Web 界面**：ADK web interface **不支持**插件
- **错误处理**：插件错误回调可以抑制异常并提供回退结果

## 📚 下一步

完成本教程后，你可以：
- 为你的具体用例创建自定义插件
- 实现监控和分析插件
- 构建安全与策略执行插件
- 探索高级插件模式和组合方式

## 🔧 故障排查

### **常见问题**

**"Missing key inputs argument" 错误**
- 确保你已创建包含 Google AI Studio API key 的 `.env` 文件
- 验证 API key 有效且具备必要权限
- 检查 `.env` 文件是否与教程文件位于同一目录

**导入错误**
- 确保已安装所有依赖：`pip install -r requirements.txt`
- 验证你使用的是 Python 3.11 或更高版本

**插件不工作**
- 记住，ADK web interface 不支持插件
- 确保你通过 Streamlit 应用或 Python 脚本运行智能体

## 🔗 其他资源

- [Google ADK Plugins Documentation](https://google.github.io/adk-docs/plugins/)
- [Plugin 回调 Hooks](https://google.github.io/adk-docs/plugins/#plugin-回调-hooks)
- [BasePlugin API Reference](https://google.github.io/adk-docs/api/python/google.adk.plugins.base_plugin.BasePlugin)
