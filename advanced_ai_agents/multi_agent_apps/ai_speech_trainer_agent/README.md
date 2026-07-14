# AI 演讲训练智能体

## 概览
AI Speech Trainer 是一个 AI 驱动的多智能体、多模态公众演讲教练，它会聆听你的说话方式、观察你的表达方式，并评估你说的内容，帮助你成为自信的公众演讲者。

无论你是在准备 TED talk、面试还是学校演示，AI Speech Trainer 都会提供个性化反馈，帮助你提升公众演讲能力，指出你的优势和弱点，并给出有价值的建议，让你表达得更好、更清晰、更自信。

本项目作为 **Global Agent Hackathon (May 2025)** 的一部分构建。它利用多智能体协作、实时反馈和多模态分析的能力，帮助任何人成为自信且高效的演讲者。

## 功能
### 核心功能
- **面部表情分析**：情绪识别和眼神接触估计
- **音频分析**：语速、音高、清晰度和填充词
- **内容评估**：基于 GPT 的结构、语气和清晰度反馈
- **个性化反馈**：平均分、整体评估、优势、弱点和改进建议

### 智能体
- **Facial Agent**：分析表情、投入度和眼神接触
- **Vocal Agent**：检测演讲问题（速度、填充词、音高）
- **Content Agent**：使用 LLMs 评估并改进内容清晰度
- **Feedback Agent**：基于评分 rubric，使用其他智能体的响应来评估演讲者
- **Coordinator Agent**：智能体团队，编排所有分析和反馈生成

## 工作原理
### **用户流程**：
1. 用户打开 Streamlit 应用，并上传自己练习演讲或演示的视频。

2. 多个智能体开始工作：

- Facial Agent 分析表情和眼神接触。
- Vocal Agent 转写演讲并检测声音属性。
- Content Agent 评估语法、结构和连贯性。
- Feedback agent 对演讲整体效果提供反馈。
- Coordinator Agent 汇总所有智能体洞察。

AI Speech Trainer 会呈现详细反馈报告，包括基于 rubric 的评分和反馈摘要。

### **核心功能**：
- 使用 OpenCV、DeepFace 和 Mediapipe landmarks 进行面部情绪识别。
- 语音转写和分析。
- 使用基于 GPT 的反馈进行内容分析。
- 汇总评估分数和反馈摘要。

### **多模态元素**：
- **Audio**：演讲输入和语音质量分析。
- **Video**：面部表情跟踪和反馈。
- **Text**：基于 GPT 的结构、清晰度和语气反馈。

## 技术栈
### AI/ML 工具
- **Agno**：用于构建多智能体协作和协调。
- **Facial Expression Tool**：面部情绪分析 - 新的自定义工具。
- **Voice Analysis Tool**：语音转写和分析 - 新的自定义工具。
- **Together API (Llama-3.3-70B-Instruct-Turbo-Free)**：LLM - 内容分析和反馈生成。

### 应用框架
- **Streamlit**：用户界面前端。
- **FastAPI**：用于后端 API endpoints。

### 语言和包
- **Python**：用于后端逻辑和智能体实现的核心语言。
- **OpenCV + DeepFace + Mediapipe**：用于面部表情分析
- **Moviepy + Faster-Whisper + Librosa**：用于语音分析

## UI 方案
UI 使用 Streamlit 构建，包括：

- Home page，包含 Video Upload 区域、按钮和显示 Transcript 的空间。
- Feedback page，用于显示评估分数、详细反馈、优势、弱点、改进建议和表现图表。

## 视觉展示
### 高层架构
<img src="visuals/ai_speech_trainer.drawio.png">

### Home Page
<img src="visuals/home.png">

### Feedback Page
<img src="visuals/feedback.png">

## 设置说明
### 1. 克隆 repo
```sh
git clone https://github.com/aminajavaid30/ai_speech_trainer.git
cd ai_speech_trainer
```

### 2. 安装依赖
```sh
pip install -r requirements.txt
```

### 3. **添加你的 API keys** - 创建包含以下内容的 .env 文件：
```sh
TOGETHER_API_KEY=...
```

### 4. 初始化后端
进入 **backend** 文件夹并运行以下命令：
```sh
uvicorn main:app --reload
```

### 5. 运行应用
进入 **frontend** 文件夹并运行以下命令：
```sh
streamlit run Home.py
```

## 团队信息
- **Team Lead**：https://github.com/aminajavaid30 - 智能体系统设计师和开发者
- **Team Members**：https://github.com/aminajavaid30 - 个人项目
- **Background/Experience**：具备软件工程和 Web 开发背景的数据科学家。有构建 AI 产品和智能体工作流的经验。

## 演示视频链接
https://youtu.be/Sb0JPUpJTGQ

## 文件夹结构
```sh
/backend
  /agents
    /tools
      - facial_expression_tool.py
      - voice_analysis_tool.py
    - content_analysis_agent.py
    - coordinator_agent.py
    - facial_expression_agent.py
    - feedback_agent.py
    - voice_analysis_agent.py
  main.py (FastAPI App)
/frontend
  /pages
    - 1 - Feedback.py
  Home.py
  page_config.py
  sidebar.py
  style.css
.env
LICENSE
README.md
requirements.txt
```

## 附加说明
- 本项目旨在利用 **Agno** 作为 AI 智能体开发平台的能力。它展示了 Agno 作为协作智能体团队的潜力：多个智能体无缝协作，解决真实世界挑战，即分析用户演讲展示，并提供综合评估和反馈，以提升公众演讲能力。每个独立智能体都有明确目标，并作为团队协同解决复杂多模态问题。

- 本项目具有巨大的进一步增强潜力。它可以作为更全面、更有用的智能体系统起点。部分建议新增功能包括：
  1. 通过不同角色场景纳入实时视频录制和对话能力。
  2. 通过 AI avatar 回放用户演讲，帮助用户学习并理解最佳演讲实践。
  3. 保留用户 session 记录。
  4. 包含表现仪表盘，用于长期跟踪用户表现。

   每项附加功能都可以通过在系统中实现特定目标导向智能体来添加。

## 限制
- 使用 **meta-llama/Llama-3.3-70B-Instruct-Turbo-Free** 作为 LLM 的 **Together API** token 限制较小，因此适用于短视频片段（15-30 秒）。
- 对于更长的视频片段，请使用其他 LLM 选项。不要忘记在 *.env* 文件中添加它们的 API keys。

## 致谢
为 **#GlobalAgentHackathonMay2025** 构建，使用 Agno、Streamlit、Together API 和 FastAPI。
