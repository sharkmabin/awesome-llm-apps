# 6.2 LLM 交互回调

本教程演示如何使用 `before_model_callback` 和 `after_model_callback` 来监控 LLM 请求和响应。

## 🎯 学习目标

- 理解 LLM 交互回调
- 学习如何监控 LLM 请求和响应
- 跟踪 token 使用量和响应时间
- 估算 API 成本
- 监控 LLM 性能指标

## 📁 项目结构

```
6_2_llm_interaction_callbacks/
├── agent.py          # Agent with LLM interaction callbacks
├── app.py            # Streamlit web interface
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

## 🔧 设置

1. **安装依赖：**
   ```bash
   pip install -r requirements.txt
   ```

2. **设置 API key：**
   ```bash
   # Create .env file
   echo "GOOGLE_API_KEY=your_api_key_here" > .env
   ```

## 🚀 运行演示

### 命令行演示
```bash
python agent.py
```

### Web 界面
```bash
streamlit run app.py
```

## 🧠 核心概念：LLM 交互监控

LLM 交互回调允许你监控 智能体 与底层语言模型之间的通信，让你了解请求、响应和性能指标。

### **LLM 交互流程**

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   User Input    │───▶│  LLM Request    │───▶│  LLM Response   │
│                 │    │   Callback      │    │   Callback      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │                       │
                              ▼                       ▼
                       ┌─────────────────┐    ┌─────────────────┐
                       │  Model API      │    │  Token Usage    │
                       │  (Gemini)       │    │  & Performance  │
                       └─────────────────┘    └─────────────────┘
```

### **回调执行时间线**

```
Timeline: ──────────────────────────────────────────────────────────▶

User Message
    │
    ▼
┌─────────────────┐
│ before_model    │ ← Records start time, model info
│ _callback       │
└─────────────────┘
    │
    ▼
┌─────────────────┐
│ LLM API Call    │ ← Actual request to Gemini
│ (Gemini 3 Flash)    │
└─────────────────┘
    │
    ▼
┌─────────────────┐
│ after_model     │ ← Calculates duration, tokens, cost
│ _callback       │
└─────────────────┘
    │
    ▼
Response to User
```

## 📖 代码讲解

### **1. 回调函数**

这些回调成对工作，用于监控完整的 LLM 交互：

**Before 回调 (`before_model_callback`)：**
- 从 `llm_request` 提取模型信息
- 记录请求时间戳
- 将数据存入 会话 state，供 after 回调 使用
- 记录请求详情（模型、时间、agent）

**After 回调 (`after_model_callback`)：**
- 从 会话 state 取回已存储的请求数据
- 计算响应时长
- 从 `llm_response.usage_metadata` 提取 token 使用量
- 根据 token 数量估算 API 成本
- 记录性能指标

### **2. 回调之间的 State 管理**

```
Session State Flow:
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│ before_callback │───▶│  Session State  │───▶│ after_callback  │
│ stores:         │    │                 │    │ retrieves:      │
│ - start_time    │    │ - llm_request_  │    │ - start_time    │
│ - model         │    │   time          │    │ - model         │
│ - prompt_length │    │ - llm_model     │    │ - prompt_length │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

### **3. 智能体 设置**

该 智能体 配置了两个回调：
- `before_model_callback`：监控请求发起
- `after_model_callback`：监控响应完成
- 使用 `InMemoryRunner` 以正确触发回调

## 🧪 测试示例

### **示例输出格式**

```
🤖 LLM Request to gemini-3-flash-preview
⏰ Request time: 19:15:30
📋 Agent: llm_monitor_agent

📝 LLM Response from gemini-3-flash-preview
⏱️ Duration: 1.45s
🔢 Tokens: 156
💰 Estimated cost: $0.0004

```

### **每个指标说明什么**

- **⏰ 请求时间**：LLM 请求发起的时间
- **⏱️ 时长**：从请求到响应的总时间
- **🔢 Tokens**：消耗的总 token 数量（输入 + 输出）
- **💰 估算成本**：基于 token 使用量的近似 API 成本

## 🔍 关键概念

### **LLM 请求监控**
- **模型信息**：跟踪正在使用的模型
- **计时**：记录请求时间戳
- **State 管理**：存储请求数据以便响应分析

### **LLM 响应监控**
- **响应时间**：计算从请求到响应的时长
- **Token 使用量**：跟踪消耗的总 token 数
- **成本估算**：近似计算 API 成本

### **使用量元数据**
- **Token 计数**：`llm_response.usage_metadata.total_token_count`
- **模型信息**：可在请求和响应中获取
- **计时数据**：存储在回调之间的 会话 state 中

## 🎯 用例

- **性能监控**：跟踪 LLM 响应时间
- **成本管理**：监控 API 使用量和成本
- **质量保证**：分析 prompt 和响应模式
- **调试**：排查 LLM 交互问题
- **分析**：收集使用统计和指标

## 🚨 常见错误

1. **回调签名不正确：**
   ```python
   # ❌ Wrong
   def before_model_callback(context, model, prompt):

   # ✅ Correct
   def before_model_callback(callback_context: CallbackContext, llm_request):
   ```

2. **token 提取方式错误：**
   ```python
   # ❌ Wrong
   tokens = llm_response.usage_metadata.get('total_token_count')

   # ✅ Correct
   tokens = getattr(llm_response.usage_metadata, 'total_token_count', 0)
   ```

3. **没有使用 InMemoryRunner：**
   ```python
   # ❌ Wrong - callbacks won't trigger
   agent.run(message)

   # ✅ Correct
   runner.run_async(...)
   ```

## 🔗 下一步

- 尝试 Tutorial 6.3: 工具 Execution 回调
- 试验不同的成本估算模型
- 添加响应质量指标
- 实现速率限制和配额管理
- 创建自定义分析 dashboard
