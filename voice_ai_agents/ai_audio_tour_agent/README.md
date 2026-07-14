# 🎧 Self-Guided AI Audio Tour Agent

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-a-self-guided-ai-audio-tour-agent)，通过详细的代码讲解、说明和最佳实践，学习如何从零构建它。**

这是一个对话式语音智能体系统，可根据用户的**位置**、**兴趣领域**和**游览时长**生成沉浸式自助语音导览。它基于多智能体架构构建，使用 OpenAI Agents SDK、实时信息检索和富有表现力的 TTS 来生成自然语音输出。

---

## 🚀 功能

### 🎙️ 多智能体架构

- **Orchestrator Agent**
  协调整体导览流程，管理过渡，并汇总所有专家智能体的内容。

- **History Agent**
  以权威语气提供有洞察力的历史叙述。

- **Architecture Agent**
  使用描述性和技术性的语气突出建筑细节、风格和设计元素。

- **Culture Agent**
  以热情语气探索当地习俗、传统和艺术遗产。

- **Culinary Agent**
  以充满热情且吸引人的语气描述标志性菜肴和饮食文化。

---

### 📍 位置感知内容生成

- 基于用户输入的**位置**动态生成内容
- 集成实时**网页搜索**以获取相关且最新的细节
- 根据用户**兴趣类别**筛选个性化内容

---

### ⏱️ 可自定义导览时长

- 可选择导览长度：**15、30 或 60 分钟**
- 时间分配会根据用户兴趣权重和地点相关性调整
- 确保各部分叙述节奏合理、比例均衡

---

### 🔊 富有表现力的语音输出

- 使用 **Gpt-4o Mini Audio** 生成高质量音频

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd voice_ai_agents/ai_audio_tour_agent
```
2. 安装所需依赖：

```bash
pip install -r requirements.txt
```
3. 获取你的 OpenAI API Key
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

- 注册 [OpenAI account](https://platform.openai.com/)（或你选择的 LLM 提供商）并获取 API key。

4. 运行 Streamlit 应用
```bash
streamlit run ai_audio_tour_agent.py
```
