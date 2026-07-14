# 🌊 流式语音智能体

一个实时语音交互示例，使用 OpenAI Agents SDK 进行连续音频流式处理。它演示高级语音流水线能力，包括实时语音检测、实时处理和轮次式对话管理。

## 🎯 本示例演示内容

- **实时音频处理**：连续音频输入和输出流
- **活动检测**：自动检测语音开始/停止
- **轮次管理**：智能处理对话轮次
- **实时智能体处理**：对话期间实时生成智能体响应
- **中断处理**：用于管理对话流程的生命周期事件
- **流式回调**：实时监控和调试

## 🧠 核心概念：流式语音流水线

流式语音流水线会实时连续处理音频。可以把它理解为一个**实时对话助手**，它会：

- 持续监听音频输入
- 自动检测你何时开始和停止说话
- 使用 AI 智能体实时处理语音
- 在响应生成时将其流式返回
- 自动管理对话轮次

```
┌─────────────────────────────────────────────────────────────┐
│                   STREAMING VOICE WORKFLOW                  │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  🎤 CONTINUOUS AUDIO INPUT                                  │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    1. REAL-TIME CAPTURE                    │
│  │  STREAMING  │    ◦ Continuous microphone input           │
│  │   AUDIO     │    ◦ Chunk-based processing                │
│  │  RECORDER   │    ◦ Activity detection                    │
│  └─────────────┘                                            │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    2. LIVE TRANSCRIPTION                   │
│  │ STREAMING   │    ◦ Real-time speech-to-text              │
│  │TRANSCRIPTION│    ◦ Turn boundary detection               │
│  └─────────────┘                                            │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    3. CONCURRENT PROCESSING                │
│  │  PARALLEL   │    ◦ Agent workflow execution              │
│  │ AGENT EXEC  │    ◦ Tool calls & handoffs                 │
│  └─────────────┘    ◦ Multiple turns in session             │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    4. STREAMING RESPONSE                   │
│  │  LIVE TTS   │    ◦ Real-time text-to-speech              │
│  │  PLAYBACK   │    ◦ Chunked audio output                  │
│  └─────────────┘    ◦ Immediate response playback           │
│       │                                                     │
│       ▼                                                     │
│  🔊 CONTINUOUS AUDIO OUTPUT                                 │
│                                                             │
│  ↺ LOOP FOR MULTIPLE TURNS                                  │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 快速开始

1. **安装语音依赖**：
   ```bash
   pip install 'openai-agents[voice]'
   pip install sounddevice numpy soundfile librosa
   ```

2. **设置环境**：
   ```bash
   cp env.example .env
   # Edit .env and add your OpenAI API key
   默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   ```

3. **运行流式语音智能体**：
   ```bash
   python agent.py
   ```

4. **开始说话**：智能体会自动检测你何时说话，并实时回应。

## 🧪 本示例包含内容

### **实时音频管理**
- **StreamedAudioRecorder**：带线程的连续麦克风输入
- **AudioPlayer**：带流管理的实时音频播放
- **活动检测**：自动检测语音开始/停止
- **轮次式处理**：智能对话管理

### **高级智能体能力**
- **多语言支持**：英语、西班牙语和法语智能体
- **增强工具**：天气、时间、提醒和新闻
- **实时移交**：流式处理期间进行语言检测
- **会话管理**：多轮对话跟踪

### **流式工具**
- `get_weather(city)`：实时天气信息
- `get_time()`：带实时更新的当前时间
- `set_reminder(message, minutes)`：演示提醒功能
- `get_news_summary()`：模拟新闻更新

### **高级监控**
- **StreamingWorkflowCallbacks**：实时事件监控
- **VoiceSessionManager**：会话生命周期管理
- **轮次跟踪**：对话分析和统计
- **生命周期事件**：轮次开始/结束事件处理

## 🎯 示例交互

### **自然对话流程**
- 开始说话 → 智能体自动检测语音
- 停顿 → 智能体立即处理并响应
- 继续说话 → 自动开始新轮次
- 单个会话中的多轮对话

### **实时工具使用**
- "What's the weather in New York?" → 立即返回天气响应
- "What time is it?" → 实时时间信息
- "Set a reminder to call Sarah in 15 minutes" → 提醒确认
- "Give me a news summary" → 当前新闻更新

### **实时语言切换**
- 使用英语说话 → 英语智能体回应
- 切换到 "¿Qué tiempo hace en Madrid?" → 西班牙语智能体接管
- 切换到 "Quelle heure est-il?" → 法语智能体回应
- 无缝语言检测和移交

## 🔧 关键实现模式

### **1. 流式流水线设置**
```python
pipeline = VoicePipeline(
    workflow=SingleAgentVoiceWorkflow(agent, callbacks=StreamingWorkflowCallbacks())
)
```

### **2. 连续音频输入**
```python
with StreamedAudioRecorder() as recorder:
    streamed_input = StreamedAudioInput()

    while session_active:
        if recorder.has_audio():
            audio_chunk = recorder.get_audio_chunk()
            streamed_input.push_audio(audio_chunk)
```

### **3. 实时音频输出**
```python
with AudioPlayer() as player:
    async for event in result.stream():
        if event.type == "voice_stream_event_audio":
            player.add_audio(event.data)
        elif event.type == "voice_stream_event_lifecycle":
            handle_turn_events(event)
```

### **4. 会话管理**
```python
class VoiceSessionManager:
    async def start_session(self):
        # Concurrent input/output processing
        input_task = asyncio.create_task(self._process_audio_input())
        output_task = asyncio.create_task(self._process_audio_output())
        await asyncio.gather(input_task, output_task)
```

## 💡 流式语音最佳实践

1. **活动检测**：让流水线自动处理语音检测
2. **轮次管理**：使用生命周期事件管理对话流程
3. **并发处理**：同时处理输入和输出流
4. **缓冲管理**：在轮次之间添加静音缓冲，使流程更自然
5. **错误恢复**：为流式失败实现稳健错误处理
6. **资源管理**：正确清理音频流和资源

## 📊 性能特征

### **流式流水线优点**
- **实时交互**：对用户语音立即响应
- **自然对话**：连续、流畅的对话
- **活动检测**：自动检测轮次边界
- **并发处理**：并行处理输入/输出
- **可扩展**：高效处理多轮对话

### **技术优势**
- **低延迟**：语音和响应之间延迟最小
- **自适应**：处理多变的语音模式
- **稳健**：自动错误恢复和继续
- **高效**：基于块处理以获得最佳性能

## 🌊 流式特性

### **自动轮次检测**
- **语音活动检测**：自动检测用户何时开始说话
- **静音检测**：识别用户何时说完
- **轮次边界**：智能对话轮次管理
- **持续监听**：始终准备接收下一次输入

### **实时处理**
- **实时转录**：说话时进行语音转文本
- **流式智能体响应**：语音期间进行 AI 处理
- **即时音频输出**：响应生成时进行文本转语音
- **并行操作**：多个流程同时运行

### **生命周期管理**
- **轮次事件**：`turn_started` 和 `turn_ended` 通知
- **会话跟踪**：多轮对话分析
- **状态管理**：正确分配和清理资源
- **中断处理**：优雅处理用户中断

## 🚨 要求与依赖

### **核心依赖**
- `openai-agents[voice]`：带语音支持的 OpenAI Agents SDK
- `sounddevice`：实时音频 I/O
- `numpy`：音频数据处理
- `threading`：并发音频处理
- `asyncio`：异步流水线管理

### **系统要求**
- **实时音频**：低延迟音频硬件
- **麦克风**：用于语音检测的高质量麦克风
- **处理能力**：足够进行实时处理的 CPU
- **网络**：用于流式 API 调用的稳定连接

## 🔗 相关示例

- **[静态语音](../static/README.md)**：轮次式语音交互
- **[Voice Pipeline Documentation](https://openai.github.io/openai-agents-python/voice/pipeline/)**：官方流水线文档
- **[Streaming Events](https://openai.github.io/openai-agents-python/voice/quickstart/)**：语音事件处理

## 🛠️ 高级自定义

### **自定义活动检测**
- 实现自定义语音检测算法
- 添加语音活动阈值
- 配置静音检测参数

### **增强会话管理**
- 跨会话添加对话记忆
- 实现用户认证
- 添加对话日志和分析

### **实时特性**
- 添加实时转录显示
- 实现实时情感分析
- 添加语音情绪检测

## 🚨 流式注意事项

### **中断处理**
SDK 当前不支持内置中断。使用生命周期事件来：
- AI 响应期间将麦克风静音（`turn_started`）
- 响应结束后取消麦克风静音（`turn_ended`）
- 优雅处理用户中断

### **性能优化**
- **缓冲区大小**：针对延迟和质量优化音频块大小
- **并发限制**：平衡处理线程以提升性能
- **内存管理**：定期清理音频缓冲区
- **网络优化**：优雅处理 API 调用失败

## 💡 实用技巧

- **从简单开始**：先使用基础流式处理，再逐步添加特性
- **监控生命周期事件**：使用回调理解轮次流程
- **测试音频硬件**：确保低延迟音频设置
- **处理边界情况**：规划网络问题和音频失败
- **为对话优化**：为自然对话流程设计智能体

## 🔗 后续步骤

掌握流式语音智能体后：
- **生产部署**：为真实应用扩展流式语音
- **自定义语音模型**：集成专门语音模型
- **多模态智能体**：结合语音、视觉和文本
- **企业语音解决方案**：构建稳健语音应用

## 🎯 故障排查

### **常见问题**
- **音频延迟**：检查音频硬件和缓冲设置
- **语音检测**：调整麦克风音量和灵敏度
- **轮次管理**：监控生命周期事件以便调试
- **资源使用**：流式处理期间监控 CPU 和内存
- **网络问题**：为 API 失败实现重试逻辑
