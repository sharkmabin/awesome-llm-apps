# 🎙️ 静态语音智能体

一个完整的语音交互示例，使用 OpenAI Agents SDK 处理预录音频输入。它演示基础语音流水线工作流，包括语音转文本、智能体处理和文本转语音能力。

## 🎯 本示例演示内容

- **静态音频处理**：一次录音，完整处理
- **语音流水线**：完整的语音转文本 → 智能体 → 文本转语音工作流
- **多智能体系统**：基于语言检测进行智能体移交
- **工具集成**：用于天气、时间和计算的语音激活工具
- **音频管理**：录音、播放和音频工具函数

## 🧠 核心概念：静态语音流水线

静态语音流水线会在一个工作流中处理完整的音频录音。可以把它理解为一个**轮次式语音助手**，它会：

- 先录下你的完整消息
- 将整段音频转录为文本
- 使用 AI 智能体和工具处理
- 将完整响应转换回语音
- 播放完整音频响应

```
┌─────────────────────────────────────────────────────────────┐
│                    STATIC VOICE WORKFLOW                    │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  🎤 RECORD AUDIO                                            |
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    1. COMPLETE RECORDING                   │
│  │   AUDIO     │    ◦ Record for fixed duration             │
│  │  CAPTURE    │    ◦ Full audio buffer                     │
│  └─────────────┘                                            │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    2. SPEECH-TO-TEXT                       │
│  │ TRANSCRIBE  │    ◦ Convert full audio to text            │
│  │   AUDIO     │    ◦ Complete transcription                │
│  └─────────────┘                                            │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    3. AGENT PROCESSING                     │
│  │   AGENT     │    ◦ Multi-agent workflow                  │
│  │ WORKFLOW    │    ◦ Tool calls & handoffs                 │
│  └─────────────┘                                            │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    4. TEXT-TO-SPEECH                       │
│  │  GENERATE   │    ◦ Convert response to audio             │
│  │   SPEECH    │    ◦ Stream audio output                   │
│  └─────────────┘                                            │
│       │                                                     │
│       ▼                                                     │
│  🔊 PLAY RESPONSE                                           │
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

3. **运行静态语音智能体**：
   ```bash
   python agent.py
   ```

## 🧪 本示例包含内容

### **多语言支持**
- **英语智能体**：带全部工具的主要助手
- **西班牙语智能体**：专门的西班牙语智能体
- **法语智能体**：专门的法语智能体
- **自动语言检测**：根据检测到的语言进行移交

### **语音激活工具**
- `get_weather(city)`：获取任意城市的天气信息
- `get_time()`：获取当前时间
- `calculate_tip(bill, percentage)`：计算账单小费

### **音频工具**
- `AudioPlayer`：使用 sounddevice 实时播放音频
- `record_audio()`：带时长控制的麦克风录音
- `create_silence()`：生成静音缓冲区
- `save_audio()` / `load_audio()`：音频文件操作

### **工作流回调**
- `WorkflowCallbacks`：监控转录、工具调用和移交
- 用于流水线监控的调试输出
- 性能跟踪和统计

## 🎯 示例交互

### **英语示例**
- "Tell me a joke" → 智能体用幽默方式回应
- "What's the weather in Tokyo?" → 调用天气工具
- "What time is it?" → 调用时间工具
- "Calculate a 20% tip on a $50 bill" → 执行计算

### **语言移交**
- "Hola, ¿cómo estás?" → 移交给西班牙语智能体
- "Bonjour, comment allez-vous?" → 移交给法语智能体
- 智能体使用检测到的语言回应

### **工具集成**
- 天气查询可用于任意语言
- 所有智能体都可使用时间和计算工具
- 根据用户请求自动调用工具

## 🔧 关键实现模式

### **1. 语音流水线设置**
```python
pipeline = VoicePipeline(
    workflow=SingleAgentVoiceWorkflow(agent, callbacks=WorkflowCallbacks())
)
```

### **2. 音频输入处理**
```python
audio_buffer = record_audio(duration=5.0)
audio_input = AudioInput(buffer=audio_buffer)
result = await pipeline.run(audio_input)
```

### **3. 音频输出流式播放**
```python
with AudioPlayer() as player:
    async for event in result.stream():
        if event.type == "voice_stream_event_audio":
            player.add_audio(event.data)
```

### **4. 多智能体配置**
```python
agent = Agent(
    name="Assistant",
    handoffs=[spanish_agent, french_agent],
    tools=[get_weather, get_time, calculate_tip]
)
```

## 💡 语音智能体最佳实践

1. **清晰录音**：确保麦克风质量良好且背景噪声尽量低
2. **简洁指令**：简短清晰的智能体指令最适合语音交互
3. **错误处理**：为录音失败实现稳健错误处理
4. **语言检测**：使用提示工程实现自动语言切换
5. **工具设计**：为语音交互设计带对话式响应的工具

## 📊 性能特征

### **静态流水线优点**
- **可预测处理**：固定录音时长
- **完整上下文**：完整话语可用于处理
- **实现更简单**：没有实时复杂性
- **更适合复杂查询**：可处理更长、更详细的请求

### **用例**
- **语音助手**：传统轮次式交互
- **语音命令**：特定任务自动化
- **语言学习**：与多语言智能体练习
- **无障碍访问**：应用的语音界面

## 🚨 要求与依赖

### **核心依赖**
- `openai-agents[voice]`：带语音支持的 OpenAI Agents SDK
- `sounddevice`：录音和播放
- `numpy`：音频数据处理
- `soundfile`：音频文件操作（可选）
- `librosa`：音频重采样（可选）

### **系统要求**
- **麦克风**：用于音频输入
- **扬声器/耳机**：用于音频输出
- **Python 3.8+**：异步支持所需

## 🔗 相关示例

- **[流式语音](../streamed/README.md)**：实时语音交互
- **[Voice Pipeline Documentation](https://openai.github.io/openai-agents-python/voice/pipeline/)**：官方流水线文档
- **[Voice Quickstart](https://openai.github.io/openai-agents-python/voice/quickstart/)**：基础语音设置

## 🛠️ 自定义选项

### **扩展音频工具**
- 添加音频效果和过滤
- 实现自定义音频格式
- 添加音频可视化

### **增强智能体能力**
- 添加更多专门语言智能体
- 实现特定领域工具
- 添加对话记忆

### **改进语音体验**
- 添加语音活动检测
- 实现自定义唤醒词
- 添加语音情绪检测

## 💡 实用技巧

- **测试音频设置**：运行前验证麦克风和扬声器
- **尝试不同时长**：根据用例调整录音时长
- **监控调试输出**：使用回调理解流水线行为
- **处理中断**：优雅处理 Ctrl+C
- **为语音优化**：保持智能体响应简洁且对话化

## 🔗 后续步骤

掌握静态语音智能体后：
- **[流式语音](../streamed/README.md)**：实现实时语音交互
- **[高级语音管线](https://openai.github.io/openai-agents-python/voice/pipeline/)**：自定义流水线配置
- **生产语音应用**：在真实应用中部署语音智能体
