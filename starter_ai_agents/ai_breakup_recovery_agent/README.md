# 💔 Breakup Recovery Agent Team

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-ai-breakup-recovery-agent-team-f29b)，通过详细的代码讲解、说明和最佳实践，学习如何从零构建它。**

这是一个由 AI 驱动的应用，旨在通过一组专门 AI 智能体提供支持、指导和情绪宣泄消息，帮助用户从分手中恢复。该应用使用 **Streamlit** 和 **Agno** 构建，并利用 **Gemini 2.0 Flash (Google Vision Model)   **。

## 🚀 功能

- 🧠 **Multi-Agent Team:**
    - **Therapist Agent:** 提供富有同理心的支持和应对策略。
    - **Closure Agent:** 撰写用户不该发送、但可用于情绪释放的消息。
    - **Routine Planner Agent:** 建议用于情绪恢复的每日例程。
    - **Brutal Honesty Agent:** 对分手提供直接、不绕弯的反馈。
- 📷 **Chat Screenshot Analysis:**
    - 上传截图进行聊天分析。
- 🔑 **API Key Management:**
    - 通过 Streamlit 侧边栏安全存储和管理你的 Gemini API keys。
- ⚡ **Parallel Execution:**
    - 智能体以协同模式处理输入，以获得全面结果。
- ✅ **User-Friendly Interface:**
    - 简洁直观的 UI，便于交互并展示智能体响应。

---

## 🛠️ 技术栈

- **Frontend:** Streamlit (Python)
- **AI Models:** Gemini 2.0 Flash (Google Vision Model)
- **Image Processing:** PIL（用于显示截图）
- **Text Extraction:** Google 的 Gemini Vision model 用于分析聊天截图
- **Environment Variables:** 在 Streamlit 中使用 `st.session_state` 管理 API keys

---

## 📦 安装

1. **克隆仓库：**
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps
   cd starter_ai_agents/ai_breakup_recovery_agent
   ```

2. **安装依赖：**
   ```bash
   pip install -r requirements.txt
   ```

4. **运行 Streamlit 应用：**
   ```bash
   streamlit run ai_breakup_recovery_agent.py
   ```

---

## 🔑 环境变量

请确保在 Streamlit 侧边栏提供你的 **Gemini API key**：

- GEMINI_API_KEY=your_google_gemini_api_key

---

## 🛠️ 使用

1. **Enter Your Feelings:**
    - 在文本区域描述你的感受。
2. **Upload Screenshot (Optional):**
    - 上传聊天截图（PNG、JPG、JPEG）用于分析。
3. **Execute Agents:**
    - 点击 **"Get Recovery Support"** 运行多智能体团队。
4. **View Results:**
    - 查看各个智能体的响应。
    - Team Leader 会提供最终摘要。

---

## 🧑‍💻 智能体概览

- **Therapist Agent**
    - 提供富有同理心的支持和应对策略。
    - 使用 **Gemini 2.0 Flash (Google Vision Model)** 和 DuckDuckGo 工具获取洞察。

- **Closure Agent**
    - 生成用于情绪释放、不会发送出去的情绪消息。
    - 确保消息真诚且真实。

- **Routine Planner Agent**
    - 创建包含均衡活动的每日恢复例程。
    - 包括自我反思、社交互动和健康的注意力转移。

- **Brutal Honesty Agent**
    - 对分手提供直接、客观的反馈。
    - 使用事实性语言，不粉饰。
