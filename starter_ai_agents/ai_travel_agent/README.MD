## 🛫 AI Travel Agent

这个 Streamlit 应用是一个由 AI 驱动的旅行智能体，使用 OpenAI GPT-4o 生成个性化旅行行程。它会自动完成研究、规划和整理理想假期的过程，让你轻松探索精彩目的地。

### 功能
- 研究并发现精彩的旅行目的地、活动和住宿
- 根据你想旅行的天数自定义行程
- 利用 GPT-4o 的能力生成智能且个性化的旅行计划
- 将行程下载为日历 (.ics) 文件，以导入 Google Calendar、Apple Calendar 或其他日历应用

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/ai_agent_tutorials/ai_travel_agent
```
2. 安装所需依赖：

```bash
pip install -r requirements.txt
```
3. 获取你的 OpenAI API Key
   - 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

- 注册 [OpenAI account](https://platform.openai.com/)（或你选择的 LLM 提供商）并获取 API key。

4. 获取你的 SerpAPI Key

- 注册 [SerpAPI account](https://serpapi.com/) 并获取 API key。

5. 运行 Streamlit 应用
```bash
streamlit run travel_agent.py
```

如需使用本地 LLM（通过 Ollama）：
```bash
streamlit run local_travel_agent.py
```

### 工作原理？

AI Travel Agent 有两个主要组件：
- **Researcher:** 根据用户的目的地和旅行时长生成搜索词，并使用 SerpAPI 搜索相关活动和住宿。
- **Planner:** 使用研究结果和用户偏好生成个性化行程草案，其中包括建议活动、餐饮选项和住宿。

### 使用日历下载功能

生成旅行行程后：
1. 点击 "Generate Itinerary" 按钮旁边出现的 "Download Itinerary as Calendar (.ics)" 按钮
2. 将 .ics 文件保存到你的电脑
3. 将文件导入你偏好的日历应用（Google Calendar、Apple Calendar、Outlook 等）
4. 行程中的每一天都会在日历中显示为全天事件
5. 每天活动的完整细节都会包含在事件描述中

此功能让你可以轻松跟踪旅行计划，并在所有设备上查看行程，即使离线也可用。

### 本地版 vs 云端版

- **travel_agent.py**：使用 OpenAI 的 GPT-4o 生成高质量行程（需要 OpenAI API key）
- **local_travel_agent.py**：使用 Ollama 进行本地 LLM 推理，不会将数据发送到外部 API（需要安装并运行 Ollama）
