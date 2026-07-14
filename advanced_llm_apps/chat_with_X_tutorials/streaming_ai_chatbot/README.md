# Streaming AI Chatbot

一个使用 Motia framework 演示 **real-time AI streaming** 和 **conversation state management** 的最小示例。
![streaming-ai-chatbot](docs/images/streaming-ai-chatbot.gif)

## 🚀 功能

- **Real-time AI Streaming**：使用 OpenAI streaming API 逐 token 生成回答
- **Live State Management**：结合消息历史实时更新对话状态
- **Event-driven Architecture**：清晰的 API → Event → Streaming Response 流程
- **Minimal Complexity**：仅用 3 个核心文件实现最大效果

## 📁 架构

```
streaming-ai-chatbot/
├── steps/
│   ├── conversation.stream.ts    # Real-time conversation state
│   ├── chat-api.step.ts         # Simple chat API endpoint
│   └── ai-response.step.ts      # Streaming AI response handler
├── package.json                 # Dependencies
├── .env.example                 # Configuration template
└── README.md                    # This file
```

## 🛠️ 设置

### 安装与设置

```bash
# Clone the repository
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_llm_apps/chat_with_X_tutorials/chat_with_llms

# Install dependencies
npm install

# Start the development server
npm run dev
```

### 配置 OpenAI API
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   ```

**Open Motia Workbench**:
   访问 `http://localhost:3000` 与 chatbot 交互

## 🔧 用法

### 发送聊天消息

**POST** `/chat`

```json
{
  "message": "Hello, how are you?",
  "conversationId": "optional-conversation-id"  // Optional: If not provided, a new conversation will be created
}
```

**Response:**
```json
{
  "conversationId": "uuid-v4",
  "message": "Message received, AI is responding...",
  "status": "streaming"
}
```

随着 AI 处理消息，响应会持续更新，可能的 status 值包括：
- `created`：初始消息状态
- `streaming`：AI 正在生成回答
- `completed`：回答已完成，并包含完整消息

完成后，响应会包含实际的 AI 消息，而不是处理中消息。

### 实时状态更新

当 AI 生成回答时，conversation state stream 会提供实时更新：

- **User messages**：立即以 `status: 'completed'` 存储
- **AI responses**：以 `status: 'streaming'` 开始，实时更新，并以 `status: 'completed'` 结束

## 🎯 演示的关键概念

### 1. **Streaming API Integration**
```typescript
const stream = await openai.chat.completions.create({
  model: 'gpt-4o-mini',
  messages: [...],
  stream: true, // Enable streaming
})

for await (const chunk of stream) {
  // Update state with each token
  await streams.conversation.set(conversationId, messageId, {
    message: fullResponse,
    status: 'streaming',
    // ...
  })
}
```

### 2. **Real-time State Management**
```typescript
export const config: StateStreamConfig = {
  name: 'conversation',
  schema: z.object({
    message: z.string(),
    from: z.enum(['user', 'assistant']),
    status: z.enum(['created', 'streaming', 'completed']),
    timestamp: z.string(),
  }),
  baseConfig: { storageType: 'state' },
}
```

### 3. **Event-driven Flow**
```typescript
// API emits event
await emit({
  topic: 'chat-message',
  data: { message, conversationId, assistantMessageId },
})

// Event handler subscribes and processes
export const config: EventConfig = {
  subscribes: ['chat-message'],
  // ...
}
```

## 🌟 为什么这个示例重要

这个示例仅用 **3 个文件** 展示了 Motia 的能力：

- **轻松实现 streaming**：实时 AI 回答，并自动更新状态
- **类型安全的 events**：从 API 到 event handlers 的端到端类型安全
- **内置 state management**：无需外部状态库
- **可扩展架构**：event-driven design 可随需求增长

非常适合展示 Motia 如何让复杂的实时应用变得简单且易维护。

## 🔑 环境变量

- `OPENAI_API_KEY`：你的 OpenAI API key（必需）
