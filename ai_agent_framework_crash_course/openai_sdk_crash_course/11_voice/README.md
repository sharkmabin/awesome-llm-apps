# 🎙️ 教程 11：语音智能体

使用 OpenAI Agents SDK 掌握支持语音的 AI 智能体！本教程演示如何结合语音转文本、文本转语音和智能体工作流，构建能够进行自然语音交互的对话式语音智能体。

## 🎯 你将学到什么

- **语音流水线架构**：完整的语音 ↔ 文本 ↔ 语音工作流
- **静态语音处理**：基于录制音频的轮次式语音交互
- **流式语音处理**：基于实时音频的实时语音对话
- **多语言支持**：自动语言检测和智能体移交
- **语音优化工具**：专门为语音交互设计工具
- **音频管理**：录音、播放和流式音频工具

## 🧠 核心概念：语音智能体

语音智能体将 AI 语言模型的能力与语音处理结合起来，创建自然的对话界面。你可以把语音智能体看作**可以自然交谈的 AI 助手**，它能够：

- 听取你的语音并转换为文本
- 使用智能 AI 智能体处理你的请求
- 像基于文本的智能体一样使用工具并做决策
- 将回复转换回自然语音
- 顺畅处理多轮对话

```
┌─────────────────────────────────────────────────────────────┐
│                     VOICE AGENT SYSTEM                      │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  🎤 USER SPEECH                                             │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    1. SPEECH-TO-TEXT                       │
│  │   AUDIO     │    ◦ Convert speech to text                │
│  │  PIPELINE   │    ◦ Handle multiple languages             │
│  └─────────────┘                                            │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    2. AGENT PROCESSING                     │
│  │    AGENT    │    ◦ Multi-agent workflows                 │
│  │ ECOSYSTEM   │    ◦ Tool calling & handoffs               │
│  └─────────────┘    ◦ Context management                    │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    3. TEXT-TO-SPEECH                       │
│  │   SPEECH    │    ◦ Convert response to speech            │
│  │ SYNTHESIS   │    ◦ Natural voice output                  │
│  └─────────────┘                                            │
│       │                                                     │
│       ▼                                                     │
│  🔊 AI RESPONSE                                             │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 教程概览

本教程演示**三种核心语音交互模式**：

### **1. 静态语音处理** (`static/`)
- **轮次式交互**：录制 → 处理 → 回复
- **完整音频处理**：先获得完整发话再处理
- **实现更简单**：更容易理解和调试
- **最适合**：语音命令、结构化交互

### **2. 流式语音处理** (`streamed/`)
- **实时交互**：持续监听和回应
- **实时音频流**：音频到达时立即处理
- **活动检测**：自动检测语音开始/停止
- **最适合**：自然对话、语音助手

### **3. Realtime 语音处理** (`realtime/`)
- **超低延迟**：基于 WebSocket 的持久连接
- **打断处理**：自然的对话打断
- **Realtime API**：OpenAI 最新的语音技术
- **最适合**：实时对话、最低延迟需求

## 📁 项目结构

```
11_voice/
├── README.md                          # This file - voice agents overview
├── static/                            # Static voice processing example
│   ├── agent.py                      # Complete static voice agent
│   ├── util.py                       # Audio recording and playback utilities
│   ├── requirements.txt              # Dependencies for static example
│   ├── env.example                   # Environment variables
│   └── README.md                     # Static voice documentation
├── streamed/                         # Streaming voice processing example
│   ├── agent.py                      # Real-time streaming voice agent
│   ├── util.py                       # Streaming audio utilities
│   ├── requirements.txt              # Dependencies for streaming example
│   ├── env.example                   # Environment variables
│   └── README.md                     # Streaming voice documentation
├── realtime/                         # Realtime voice processing example
│   ├── agent.py                      # Basic realtime voice agent
│   ├── requirements.txt              # Dependencies for realtime example
│   ├── env.example                   # Environment variables
│   └── README.md                     # Realtime voice documentation
└── __init__.py                       # Module initialization
```

## 🎯 学习目标

完成本教程后，你将理解：
- ✅ 如何构建完整的语音交互流水线
- ✅ 静态语音处理和流式语音处理的区别
- ✅ 如何使用 移交 实现多语言语音智能体
- ✅ 面向语音优化的智能体设计最佳实践
- ✅ 实时音频处理和流式传输技术

## 🚀 开始使用

### **前置要求**

1. **安装带语音支持的 OpenAI Agents SDK**：
   ```bash
   pip install 'openai-agents[voice]'
   ```

2. **安装音频依赖项**：
   ```bash
   pip install sounddevice numpy soundfile librosa
   ```

3. **设置环境变量**：
   ```bash
   cp static/env.example static/.env
   cp streamed/env.example streamed/.env
   # 编辑 .env 文件并添加你的 OpenAI API key
   默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   ```

### **快速开始选项**

**选项 1：静态语音（推荐给初学者）**
```bash
cd static/
python agent.py
```

**选项 2：流式语音（进阶）**
```bash
cd streamed/
python agent.py
```

**选项 3：Realtime 语音（超低延迟）**
```bash
cd realtime/
python agent.py
```

## 🧪 语音智能体能力

### **多语言支持**
两个示例都包含：
- **English 智能体**：拥有完整工具访问权限的主助手
- **Spanish 智能体**：专门的西班牙语助手
- **French 智能体**：专门的法语助手
- **自动语言检测**：根据检测到的语言无缝 移交

### **语音优化工具**
- `get_weather(city)`：使用适合语音的回复提供天气信息
- `get_time()`：使用自然语音输出当前时间
- `calculate_tip(bill, percentage)`：为语音查询计算小费
- `set_reminder(message, minutes)`：语音激活提醒（仅流式）
- `get_news_summary()`：适合语音播报的新闻更新（仅流式）

### **音频处理功能**
- **高质量录音**：24kHz 音频采集
- **实时播放**：低延迟音频输出
- **活动检测**：自动语音边界检测（流式）
- **错误恢复**：稳健的音频流水线错误处理

## 🔧 关键语音智能体模式

### **1. 基础语音流水线**
```python
from agents.voice import VoicePipeline, SingleAgentVoiceWorkflow

pipeline = VoicePipeline(
    workflow=SingleAgentVoiceWorkflow(agent)
)
```

### **2. 静态音频处理**
```python
from agents.voice import AudioInput

audio_buffer = record_audio(duration=5.0)
audio_input = AudioInput(buffer=audio_buffer)
result = await pipeline.run(audio_input)
```

### **3. 流式音频处理**
```python
from agents.voice import StreamedAudioInput

streamed_input = StreamedAudioInput()
result = await pipeline.run(streamed_input)

# Push audio chunks in real-time
streamed_input.push_audio(audio_chunk)
```

### **4. 多语言智能体设置**
```python
spanish_agent = Agent(
    name="Spanish",
    handoff_description="A spanish speaking agent.",
    instructions="Speak in Spanish only..."
)

main_agent = Agent(
    name="Assistant",
    handoffs=[spanish_agent, french_agent],
    instructions="If user speaks Spanish, handoff to Spanish agent..."
)
```

## 💡 语音智能体最佳实践

### **面向语音的智能体设计**
1. **简洁指令**：语音交互最适合简短指令
2. **对话式回复**：按自然语音模式设计回复
3. **清晰的工具说明**：使用适合语音的工具命名和描述
4. **语言处理**：实现清晰的语言检测逻辑

### **音频质量**
1. **良好硬件**：使用高质量麦克风和扬声器
2. **降噪**：录音时尽量减少背景噪声
3. **音频电平**：确保合适的输入/输出音量
4. **延迟优化**：配置音频缓冲区以尽量降低延迟

### **错误处理**
1. **优雅失败**：妥善处理音频设备故障
2. **网络问题**：为 API 调用实现重试逻辑
3. **用户打断**：允许从语音会话中干净退出
4. **资源清理**：正确关闭音频流和资源

## 🧪 示例语音交互

### **英语对话**
- "Tell me a joke" → 幽默回复
- "What's the weather in London?" → 天气工具调用
- "What time is it?" → 当前时间
- "Calculate a 18% tip on a $75 bill" → 小费计算

### **语言切换**
- "Hola, ¿qué tiempo hace en Madrid?" → 西班牙语智能体回复
- "Bonjour, quelle heure est-il?" → 法语智能体回复
- 无缝语言检测和智能体移交

### **多轮对话（流式）**
- 自然的来回对话
- 跨轮次保留上下文
- 在对话中使用工具

## 📊 静态与流式对比

| Feature | Static Voice | Streaming Voice |
|---------|-------------|-----------------|
| **Processing** | Turn-based | Real-time |
| **Complexity** | Simpler | More complex |
| **Latency** | Higher | Lower |
| **Use Cases** | Commands, queries | Conversations |
| **Activity Detection** | Manual | Automatic |
| **Resource Usage** | Lower | Higher |
| **User Experience** | Structured | Natural |

## 🚨 要求与依赖

### **核心依赖项**
- `openai-agents[voice]`：支持语音的 Agents SDK
- `sounddevice`：实时音频 I/O
- `numpy`：音频数据处理
- `soundfile`：音频文件操作（可选）
- `librosa`：音频重采样（可选）

### **系统要求**
- **Python 3.8+**：异步支持所需
- **音频硬件**：麦克风和扬声器/耳机
- **处理能力**：足够支撑实时音频处理的 CPU
- **网络**：用于 OpenAI API 调用的稳定网络

## 🔗 相关文档

- **[Voice Quickstart](https://openai.github.io/openai-agents-python/voice/quickstart/)**：官方语音智能体设置指南
- **[Voice Pipelines](https://openai.github.io/openai-agents-python/voice/pipeline/)**：高级流水线配置
- **[智能体 Fundamentals](../1_starter_agent/README.md)**：基础智能体概念
- **[Multi-智能体 Systems](../9_multi_agent_orchestration/README.md)**：智能体移交 与编排

## 🚨 故障排除

### **音频问题**
- **没有麦克风输入**：检查音频设备权限和设置
- **音频质量差**：确认麦克风音量和背景噪声情况
- **播放问题**：测试扬声器/耳机配置
- **延迟问题**：优化音频缓冲区大小

### **语音流水线问题**
- **转写错误**：确保语音清晰且音频质量良好
- **智能体回复**：确认 API key 和网络连接
- **语言检测**：使用清晰的语言示例进行测试
- **移交 失败**：检查智能体指令和 移交 逻辑

### **性能问题**
- **CPU 占用高**：监控实时处理负载
- **内存泄漏**：确保正确清理音频流
- **网络超时**：为 API 调用实现重试逻辑
- **资源冲突**：检查音频设备冲突

## 💡 专业提示

- **从静态开始**：先掌握静态语音处理，再尝试流式
- **测试音频设置**：开发前确认硬件配置
- **监控调试输出**：使用 回调 理解流水线行为
- **为语音优化**：专门为对话式交互设计智能体
- **处理边界情况**：为网络问题、音频故障和用户打断做好计划

## 🔗 下一步

掌握语音智能体后：
- **生产部署**：扩展语音智能体以支持真实世界应用
- **自定义语音模型**：集成专用语音识别/合成
- **多模态智能体**：结合语音、视觉和文本能力
- **企业语音解决方案**：构建稳健的商业语音应用
