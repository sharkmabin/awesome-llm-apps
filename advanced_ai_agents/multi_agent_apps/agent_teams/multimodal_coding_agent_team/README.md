# 💻 使用 o3-mini 和 Gemini 的多模态 AI 编码智能体团队

这是一个 AI 驱动的 Streamlit 应用，可作为你的个人编码助手，由多个基于新 o3-mini model 构建的智能体提供支持。你也可以上传编程题图片或用文本描述问题，AI 智能体会进行分析、生成最优解，并在沙箱环境中执行。

## 功能
#### 多模态问题输入
- 上传编程题图片（支持 PNG、JPG、JPEG）
- 用自然语言输入问题
- 自动从图片中提取问题
- 交互式问题处理

#### 智能代码生成
- 生成具备最佳时间/空间复杂度的最优解
- 输出清晰、带文档的 Python 代码
- 类型提示和合适文档
- 边界情况处理

#### 安全代码执行
- 沙箱代码执行环境
- 实时执行结果
- 错误处理和解释
- 30 秒执行超时保护

#### 多智能体架构
- Vision Agent (Gemini-2.0-flash) 用于图像处理
- Coding Agent (OpenAI- o3-mini) 用于生成解决方案
- Execution Agent (OpenAI) 用于运行代码和分析结果
- E2B Sandbox 用于安全代码执行

## 如何运行

按以下步骤设置并运行应用：
- 从这里获取 OpenAI API key：https://platform.openai.com/
- 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
- 从这里获取 Google (Gemini) API key：https://makersuite.google.com/app/apikey
- 从这里获取 E2B API key：https://e2b.dev/docs/getting-started/api-key

1. **克隆仓库**
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd advanced_ai_agents/multi_agent_apps/agent_teams/multimodal_coding_agent_team
   ```

2. **安装依赖**
    ```bash
    pip install -r requirements.txt
    ```

3. **运行 Streamlit 应用**
    ```bash
    streamlit run ai_coding_agent_o3.py
    ```

4. **配置 API Keys**
   - 在侧边栏输入你的 API keys
   - 完整功能需要全部三个 keys（OpenAI、Gemini、E2B）

## 使用方法
1. 上传编程题图片，或输入你的问题描述
2. 点击 "Generate & Execute Solution"
3. 查看带完整文档的生成解法
4. 查看执行结果和任何生成的文件
5. 审查任何错误消息或执行超时
