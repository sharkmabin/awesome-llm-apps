# ThinkPath Chatbot  🧠
*集成本地 LLM 的战略思考助手*
*引导式回答 Chatbot*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Node.js](https://img.shields.io/badge/Node.js-18+-green.svg)](https://nodejs.org/)
[![Electron](https://img.shields.io/badge/Electron-27+-blue.svg)](https://electronjs.org/)
[![Ollama](https://img.shields.io/badge/Ollama-Compatible-orange.svg)](https://ollama.ai/)

> **停止过度生成。开始战略性思考。**

ThinkPath AI 通过引入 **guided thinking paths** 改变你与语言模型交互的方式，让你可以逐步精确控制 AI 对任意主题深入到什么程度。

<video width="100%" controls>
  <source src="https://github.com/Ahmed-G-ElTaher/ThinkPath-Chatbot/blob/main/github%20thinkpath%20video.mp4" type="video/mp4">
  你的浏览器不支持 video tag。
</video>


## 🎯 **我们解决的问题**

### 使用 ThinkPath AI 之前：
- ❌ **Token Waste**：当你只需要部分分析时，AI 会生成完整回答
- ❌ **Over-Information**：被你并未要求的细节淹没
- ❌ **No Control**：无法在 AI 思考过程中暂停，并探索不同方向
- ❌ **Linear Thinking**：被困在一种方法里，难以轻松切换视角
- ❌ **High Costs**：为你不需要或不想要的 tokens 付费

### 使用 ThinkPath AI：
- ✅ **Precision Control**：获得你所需深度的精确分析
- ✅ **Cost Efficiency**：只为你选择的 thinking steps 付费
- ✅ **Strategic Flexibility**：动态切换不同方法
- ✅ **Incremental Discovery**：逐步建立理解
- ✅ **Complete Privacy**：一切都在你的机器本地运行

## 🚀 **主要功能**

### 🧭 **Guided Thinking Paths**
- **Dynamic Path Generation**：AI 为每个问题创建 4 种不同的 thinking approaches
- **Step-by-Step Execution**：点击任意 step，执行该方法直到该点
- **Cumulative Logic**：Step 3 = Steps 1 + 2 + 3 一起执行
- **Visual Progress**：准确查看哪些 steps 已完成

### 🔄 **Adaptive Conversation**
- **Auto-Path Updates**：每次回答后生成新的 thinking approaches
- **Context Awareness**：paths 基于对话历史构建
- **Continuation Focus**：next steps 始终与当前进展相关

### 🎨 **Professional Interface**
- **Modern Design**：受专业工具启发的清爽、直观界面
- **Window Controls**：原生 minimize、maximize、close buttons
- **Structured Responses**：粗体文本、bullet points 和专业格式
- **Keyboard Shortcuts**：快速导航和控制

### 🔒 **Complete Privacy**
- **Local Processing**：所有 AI 都通过 Ollama 在你的机器上运行
- **No Data Sharing**：对话永远不会离开你的电脑
- **Offline Capable**：无需互联网连接即可工作
- **Model Choice**：使用任意 Ollama-compatible model（Llama、Gemma 等）

## 📊 **成本对比**

| 场景 | Traditional Chat | ThinkPath AI | Savings |
|----------|-----------------|--------------|---------|
| 快速澄清 | 500 tokens | 150 tokens | **70%** |
| 局部分析 | 1200 tokens | 400 tokens | **67%** |
| 探索选项 | 2000 tokens | 600 tokens | **70%** |
| 复杂策略 | 3500 tokens | 1000 tokens | **71%** |

*基于用户通常只需要局部分析的典型使用模式*

## 🛠 **安装**

### 前置条件
- [Node.js](https://nodejs.org/)（v18 或更高版本）
- 已安装并运行 [Ollama](https://ollama.ai/)
- 已下载至少一个语言模型

### 快速开始

1. **克隆 repository**
   ```bash
   git clone https://github.com/Ahmed-G-ElTaher/ThinkPath-Chatbot.git
   cd thinkpath-ai
   ```

2. **安装依赖**
   ```bash
   npm install
   ```

3. **设置 Ollama 并下载一个 model**
   ```bash
   # Install Ollama (if not already installed)
   # Visit https://ollama.ai/download

   # Download a fast model
   ollama pull gemma3:1b

   # Or a more capable model
   ollama pull llama3.1:8b
   ```

4. **配置 model**（如需要）
   ```bash
   # Edit main.js line 45 to match your model
   model: 'gemma3:1b'  # Change to your preferred model
   ```

5. **运行应用**
   ```bash
   npm start
   ```

## 💡 **工作原理**

### 1. **提出任意问题**
输入你的问题，ThinkPath AI 会生成 4 种不同的 thinking approaches：
- Analytical、Creative、Practical、Comprehensive
- 或上下文特定 paths，如 "Technical Deep Dive"、"Business Impact" 等

### 2. **选择你的 Path 和 Step**
每种方法有 3 个 steps。点击任意 step，执行该 path 直到该点：
- Step 1：只执行第一步
- Step 2：执行 steps 1 和 2
- Step 3：执行全部三个 steps

### 3. **获得结构化回答**
AI 会提供详细分析，包括：
- 清晰的 step-by-step breakdown
- 加粗的 key terms 和 concepts
- 用于清晰表达的 bullet points
- 进展 summary

### 4. **继续探索**
每次回答后，新的 thinking paths 会自动出现，并基于你的对话上下文继续构建。

## 🎯 **使用场景**

### 💻 **Software Development & Debugging**
- 可控制分析深度的 model debugging
- 使用多种技术方法进行 architecture planning
- 聚焦且逐步推进的 code review
- 通过系统性调查进行 performance optimization

### 🤖 **Machine Learning & AI**
- 不产生信息过载的 training issue diagnosis
- 带引导实验的 hyperparameter tuning
- 逐步探索 model architecture
- 使用结构化方法进行 data pipeline debugging

### 📊 **Data Science**
- 多视角 exploratory data analysis
- 增量发现式 feature engineering
- 可控复杂度的 statistical analysis
- 带 step-by-step breakdown 的 visualization planning

### 💼 **Technical Leadership**
- 通过引导式分析做 system architecture decisions
- 通过结构化对比做 technology stack evaluation
- 聚焦调查 technical debt assessment
- 使用有条理的方法进行 team problem-solving

## ⚙️ **配置**

### Model 选择
编辑 `main.js` 以使用不同 models：
```javascript
// Line 45: Change the model name
model: 'llama3.1:8b'  // or 'gemma3:1b', 'mistral:7b', etc.
```

### UI 自定义
修改 `index.html` CSS 以调整：
- Color schemes
- Typography
- Layout preferences
- Window styling

### Keyboard Shortcuts
- `Ctrl/Cmd + W` - 关闭窗口
- `Ctrl/Cmd + M` - 最小化窗口
- `F11` - 切换最大化
- `Ctrl/Cmd + R` - 刷新 thinking paths

## 🔮 **未来开发**

### 🎯 **计划功能**
- [ ] **Multi-Model Support**：同时运行多个 models，获得不同视角
- [ ] **Custom Thinking Templates**：创建并保存你自己的 thinking approaches
- [ ] **Conversation Export**：将 thinking sessions 保存为结构化 documents
- [ ] **Voice Integration**：通过 speech-to-text 实现自然交互
- [ ] **Team Collaboration**：与 team members 分享 thinking sessions
- [ ] **Analytics Dashboard**：追踪 thinking patterns 和 productivity
- [ ] **Plugin System**：用 custom tools 扩展功能
- [ ] **Mobile App**：支持 cloud sync 的 iOS/Android 版本

### 🏗 **潜在应用**

#### 🎓 **Education Sector**
- **Socratic Learning Platform**：引导学生逐步解决问题
- **Research Assistant**：帮助学生用结构化思考探索主题
- **Thesis Planning**：将复杂研究拆解为可管理 steps

#### 🏥 **Healthcare**
- **Diagnostic Support**：多方法 medical analysis（symptoms → differential → testing）
- **Treatment Planning**：逐步制定 care plan
- **Medical Education**：带引导分析的 case-based learning

#### ⚖️ **Legal**
- **Case Analysis**：针对复杂 cases 的多种 legal approaches
- **Contract Review**：系统化 document analysis
- **Legal Research**：结构化探索 legal precedents

#### 🏭 **Enterprise**
- **Decision Support**：通过 guided thinking 进行 strategic planning
- **Risk Assessment**：多视角 risk analysis
- **Training Programs**：通过 structured learning 发展技能

#### 🔬 **Research & Development**
- **Scientific Method**：Hypothesis → Experiment → Analysis 工作流
- **Innovation Labs**：系统性 ideation 和 validation
- **Patent Analysis**：多角度 IP research

## 🤝 **贡献**

欢迎贡献！你可以这样参与：

1. **Fork 该 repository**
2. **创建 feature branch**：`git checkout -b feature/amazing-feature`
3. **Commit changes**：`git commit -m 'Add amazing feature'`
4. **Push to branch**：`git push origin feature/amazing-feature`
5. **Open a Pull Request**

### 开发方向
- **UI/UX Improvements**：更好的视觉设计和用户体验
- **Model Integration**：支持新的 LLM providers
- **Performance**：优化以获得更快响应速度
- **Features**：新的 thinking methodologies 和 tools
- **Documentation**：tutorials、guides 和 examples

## 🙏 **致谢**

- **Ollama**：让本地 LLM deployment 更易用
- **Electron**：提供 cross-platform desktop app framework
- **AI Community**：推动 open-source language models 发展
- **Strategic Thinking**：灵感来自 consulting methodologies 和 structured problem-solving


---

**为重视精确、隐私和控制的 strategic thinkers 构建。**

*停止过度生成。用 ThinkPath AI 开始战略性思考。*

**与 Claude AI 协作开发** - 展示软件开发的未来在于深思熟虑的 human-AI partnership：AI 放大人类创造力和战略思考，而不是取代它们。🤖🤝👨‍💻
