# AI 健康与健身规划智能体 🏋️‍♂️

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-a-personal-health-and-fitness-ai-agent-using-google-gemini)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

**AI Health & Fitness Planner** 是一个由 Agno AI Agent framework 驱动的个性化健康与健身智能体。该应用基于年龄、体重、身高、活动水平、饮食偏好和健身目标等用户输入，生成定制饮食和健身计划。

## 功能

- **Health Agent 和 Fitness Agent**
    - 该应用包含两个 phidata 智能体，分别专注提供饮食建议和健身/训练建议。

- **个性化饮食计划**：
  - 生成详细餐食计划（早餐、午餐、晚餐和加餐）。
  - 包含水分、电解质和纤维摄入等重要考量。
  - 支持 Keto、Vegetarian、Low Carb 等多种饮食偏好。

- **个性化健身计划**：
  - 基于健身目标提供定制训练安排。
  - 覆盖热身、主要训练和放松。
  - 包含可执行健身建议和进度跟踪建议。

- **交互式 Q&A**：允许用户围绕计划提出后续问题。


## 要求

该应用需要以下 Python 库：

- `agno`
- `google-generativeai`
- `streamlit`

请确保通过 `requirements.txt` 文件按指定版本安装这些依赖。

## 如何运行

按以下步骤设置并运行应用：
在开始之前，请先在这里获取 Google AI 提供的免费 Gemini API Key：https://aistudio.google.com/apikey

1. **克隆仓库**：
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/single_agent_apps/ai_health_fitness_agent
   ```

2. **安装依赖**
    ```bash
    pip install -r requirements.txt
    ```
3. **运行 Streamlit 应用**
    ```bash
    streamlit run health_agent.py
    ```

