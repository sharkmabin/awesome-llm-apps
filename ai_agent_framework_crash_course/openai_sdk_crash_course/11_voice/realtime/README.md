# ⚡ Realtime 语音智能体

这是一个使用 OpenAI Realtime API 的基础 realtime 语音智能体示例。它以最少设置演示了超低延迟语音对话所需的核心组件。

## 🎯 本示例演示内容

- **核心 Realtime 组件**：RealtimeAgent、RealtimeRunner 和 RealtimeSession
- **基础语音对话**：超低延迟语音交互
- **函数工具**：可在语音对话期间调用的简单工具
- **智能体移交**：基础移交 到专门智能体
- **事件处理**：realtime 会话所需的基础事件处理

## 🧠 核心概念：Realtime 语音处理

Realtime 智能体使用 OpenAI Realtime API 提供**超低延迟语音对话**。不同于传统语音流水线，realtime 智能体会保持持久 WebSocket 连接，从而立即处理音频。你可以把 realtime 智能体看作**实时对话伙伴**，它能够：

- 以极低延迟处理音频并立即回应
- 在对话中优雅处理打断
- 保持持久连接，让对话流程更自然
- 支持实时工具执行和智能体移交
- 在实时生成期间应用安全护栏

基于[官方文档](https://openai.github.io/openai-agents-python/realtime/quickstart/)，realtime 智能体能以尽可能低的延迟实现自然语音对话。

```
┌─────────────────────────────────────────────────────────────┐
│                   REALTIME VOICE WORKFLOW                   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  🎤 LIVE AUDIO INPUT                                        |
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    1. WEBSOCKET CONNECTION                 │
│  │ PERSISTENT  │    ◦ Continuous audio streaming            │
│  │ CONNECTION  │    ◦ Ultra-low latency pipeline            │
│  └─────────────┘    ◦ Real-time processing                  │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    2. INSTANT PROCESSING                   │
│  │ REALTIME    │    ◦ Immediate speech recognition          │
│  │ AGENTS      │    ◦ Live agent reasoning                  │
│  └─────────────┘    ◦ Real-time tool execution              │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    3. IMMEDIATE RESPONSE                   │
│  │   LIVE      │    ◦ Real-time audio generation            │
│  │ RESPONSE    │    ◦ Streaming audio output                │
│  └─────────────┘    ◦ Interruption handling                 │
│       │                                                     │
│       ▼                                                     │
│  🔊 INSTANT AUDIO OUTPUT                                    |
│                                                             │
│  ↺ CONTINUOUS CONVERSATION LOOP                             │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 快速开始

1. **安装 OpenAI Agents SDK**：
   ```bash
   pip install openai-agents
   ```

2. **设置环境**：
   ```bash
   cp env.example .env
   # 编辑 .env 并添加你的 OpenAI API key
   默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   ```

3. **运行基础 realtime 智能体**：
   ```bash
   python agent.py
   ```

4. **开始说话**：智能体会实时回应。可以试试：
   - "What's the weather in Paris?"
   - "Book appointment tomorrow at 2pm"

## 🧪 本示例包含什么

### **核心 Realtime 组件**
基于[官方指南](https://openai.github.io/openai-agents-python/realtime/guide/)：
- **RealtimeAgent**：带有指令、工具和 移交 的智能体
- **RealtimeRunner**：管理配置并返回会话
- **RealtimeSession**：带事件流的单个对话会话

### **基础函数工具**
- `get_weather(city)`：简单天气信息
- `book_appointment(date, time, service)`：基础预约预订

### **简单智能体移交**
- **Main Assistant**：通用对话智能体
- **Billing 智能体**：专门的账单支持（演示 移交 模式）

### **基础事件处理**
- **音频转写**：用户和助手语音转写
- **工具调用**：函数执行通知
- **错误事件**：基础错误处理

## 🎯 示例语音交互

### **基础对话**
- "What's the weather in Paris?" → 调用工具并立即回复
- "Book appointment tomorrow at 2pm" → 预约预订工具

### **智能体移交**
- "I need help with billing" → 移交 到账单支持智能体

## 🔧 关键实现模式

基于[官方指南](https://openai.github.io/openai-agents-python/realtime/guide/)：

### **1. 创建 RealtimeAgent**
```python
from agents.realtime import RealtimeAgent

agent = RealtimeAgent(
    name="Assistant",
    instructions="You are a helpful voice assistant...",
    tools=[get_weather, book_appointment],
    handoffs=[realtime_handoff(billing_agent)]
)
```

### **2. 设置 RealtimeRunner**
```python
from agents.realtime import RealtimeRunner

runner = RealtimeRunner(
    starting_agent=agent,
    config={
        "model_settings": {
            "model_name": "gpt-4o-realtime-preview",
            "voice": "alloy",
            "modalities": ["text", "audio"]
        }
    }
)
```

### **3. 启动会话并处理事件**
```python
session = await runner.run()

async with session:
    async for event in session:
        if event.type == "response.audio_transcript.done":
            print(f"Assistant: {event.transcript}")
```

## 💡 基础 Realtime 概念

来自[官方指南](https://openai.github.io/openai-agents-python/realtime/guide/)：

1. **会话流程**：创建智能体 → 设置 runner → 启动会话 → 处理事件
2. **事件处理**：监听音频转写、工具调用和错误
3. **语音配置**：从 6 种语音中选择（alloy、echo、fable、onyx、nova、shimmer）
4. **轮次检测**：服务端语音活动检测，用于自然对话

## 📊 Realtime 与传统语音对比

| Feature | Traditional Voice | Realtime Voice |
|---------|------------------|----------------|
| **Latency** | 2-5 seconds | <500ms |
| **Connection** | Request/Response | Persistent WebSocket |
| **Interruptions** | Limited | Natural handling |
| **Audio Processing** | Batched | Streaming |
| **工具 Execution** | Turn-based | Real-time |
| **Conversation Flow** | Structured | Natural |
| **API** | REST endpoints | WebSocket events |

## 🌟 高级 Realtime 功能

### **语音活动检测（VAD）**
- **Server VAD**：OpenAI 优化的语音检测
- **可配置阈值**：为不同环境调整灵敏度
- **静音检测**：智能识别轮次边界
- **前缀填充**：准确捕获语音起点

### **音频配置选项**
- **语音选择**：从 6 种不同语音中选择（alloy、echo、fable、onyx、nova、shimmer）
- **音频格式**：支持 PCM16、G.711 μ-law 和 G.711 A-law
- **转写模型**：用于语音转文本的 Whisper 集成
- **多模态支持**：文本和音频模态

### **实时护栏**
基于[指南文档](https://openai.github.io/openai-agents-python/realtime/guide/)，realtime 护栏 具有以下特点：
- **去抖动**：周期性运行（不是每个词都运行）以提升性能
- **可配置**：可调整 debounce 长度（默认 100 个字符）
- **非阻塞**：不抛出异常，而是生成事件
- **实时**：触发时可以立即打断回复

### **会话事件类型**
- **音频事件**：`response.audio.delta`、`response.audio.done`
- **转写事件**：`response.audio_transcript.done`、`input_audio_transcription.completed`
- **工具事件**：`response.function_call_arguments.done`
- **生命周期事件**：`会话.created`、`会话.updated`、`response.done`
- **错误事件**：`error`、`护栏_tripped`

## 🚨 要求与依赖

### **核心依赖项**
- `openai-agents>=1.0.0`：带 realtime 支持的 OpenAI Agents SDK
- `python-dotenv>=1.0.0`：环境变量管理
- Python 3.9 或更高版本（realtime 功能所需）

### **API 要求**
- **OpenAI API Key**：访问 Realtime API 所需
- **模型访问权限**：访问 `gpt-4o-realtime-preview` 模型
- **WebSocket 支持**：用于持久连接的稳定网络连接

### **系统要求**
- **实时能力**：低延迟网络连接
- **音频硬件**：用于语音交互的麦克风和扬声器
- **处理能力**：足够支撑实时音频处理的 CPU

## 🔧 配置选项

### **模型设置**
```python
"model_settings": {
    "model_name": "gpt-4o-realtime-preview",  # Realtime model
    "voice": "alloy",                         # Voice selection
    "modalities": ["text", "audio"],          # Supported modalities
    "input_audio_format": "pcm16",           # Audio input format
    "output_audio_format": "pcm16"           # Audio output format
}
```

### **轮次检测设置**
```python
"turn_detection": {
    "type": "server_vad",           # Voice activity detection
    "threshold": 0.5,               # Detection sensitivity (0.0-1.0)
    "prefix_padding_ms": 300,       # Audio padding before speech
    "silence_duration_ms": 200      # Silence to detect turn end
}
```

### **转写配置**
```python
"input_audio_transcription": {
    "model": "whisper-1",           # Transcription model
    "language": "en",               # Language preference
    "prompt": "Custom prompt..."    # Domain-specific terms
}
```

## 🛡️ 安全与护栏

### **实时安全功能**
- **去抖动处理**：护栏周期性运行以提升性能
- **立即干预**：可实时打断不安全回复
- **基于事件的告警**：生成 `护栏_tripped` 事件，而不是抛出异常
- **可配置灵敏度**：根据需求调整 debounce 长度

### **安全实现**
```python
@output_guardrail
def sensitive_data_guardrail(ctx, agent, output: str) -> GuardrailFunctionOutput:
    if contains_sensitive_data(output):
        return GuardrailFunctionOutput(
            tripwire_triggered=True,
            output_info="Blocked sensitive data"
        )
    return GuardrailFunctionOutput(tripwire_triggered=False)
```

## 🎯 生产注意事项

### **性能优化**
- **连接管理**：保持持久 WebSocket 连接
- **错误恢复**：实现自动重连逻辑
- **资源监控**：跟踪会话期间的内存和 CPU 使用
- **事件处理**：为高吞吐场景优化事件处理

### **可扩展模式**
- **会话隔离**：每个用户都有独立的 realtime 会话
- **负载均衡**：将会话分发到多个实例
- **连接池**：高效管理 WebSocket 连接
- **优雅关闭**：正确处理会话清理

### **监控与分析**
- **事件跟踪**：监控所有 realtime 事件以获得洞察
- **性能指标**：跟踪延迟、吞吐量和错误率
- **用户分析**：分析对话模式和成功率
- **安全指标**：监控护栏触发和效果

## 🚨 Beta 注意事项

如[官方文档](https://openai.github.io/openai-agents-python/realtime/quickstart/)所述，realtime 智能体目前处于 beta 阶段。请考虑：

- **API 稳定性**：随着 API 演进，可能出现破坏性变更
- **功能开发**：可能会定期加入新能力
- **测试要求**：生产部署前建议进行充分测试
- **反馈渠道**：提供反馈，帮助改进 realtime 体验

## 💡 专业提示

- **从简单开始**：先从基础 realtime 对话开始，再添加复杂功能
- **监控事件**：使用完整事件日志理解行为
- **优化护栏**：在安全性和实时性能需求之间取得平衡
- **测试打断**：确保自然处理对话打断
- **为规模化做准备**：为生产负载设计会话管理

## 🔗 相关文档

- **[Realtime Quickstart](https://openai.github.io/openai-agents-python/realtime/quickstart/)**：官方入门指南
- **[Realtime Guide](https://openai.github.io/openai-agents-python/realtime/guide/)**：完整 realtime 文档
- **[语音智能体](../README.md)**：所有语音智能体能力概览
- **[智能体基础](../../1_starter_agent/README.md)**：基础智能体概念

## 🎯 故障排除

### **常见问题**
- **高延迟**：检查网络连接和 WebSocket 稳定性
- **音频质量**：确认麦克风设置和音频格式
- **事件处理**：监控事件处理性能和错误
- **护栏性能**：根据实时需求优化 debounce 设置
- **模型访问**：确保可以访问 `gpt-4o-realtime-preview` 模型

### **调试策略**
- **事件日志**：启用完整事件调试
- **连接监控**：跟踪 WebSocket 连接健康状态
- **性能分析**：监控会话期间的 CPU 和内存使用
- **音频流水线**：确认音频输入/输出处理

## 🚀 下一步

掌握 realtime 语音智能体后：
- **生产部署**：扩展 realtime 智能体用于生产
- **自定义集成**：将 realtime 语音构建到现有应用中
- **高级功能**：探索前沿 realtime 能力
- **多模态体验**：将 realtime 语音与其他模态结合
