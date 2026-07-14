# Contextual AI RAG Agent

这是一个集成 Contextual AI 托管 RAG 平台的 Streamlit app。你可以创建 datastore、摄取文档、启动智能体，并基于自己的数据进行 grounded chat。

## 功能

- 将文档摄取到 Contextual AI datastores
- 创建绑定到一个或多个 datastores 的智能体
- 通过 Contextual 的 Grounded Language Model (GLM) 生成响应，获得忠实且基于检索的答案
- 根据查询相关性和自定义指令（多语言）对检索文档重新排序
- 检索可视化（显示归因页面图像和元数据）
- 使用自定义 rubric 通过 LMUnit 评估答案


## 前置条件

- Contextual AI account 和 API key（Dashboard → API Keys）

### 生成 API key

1. 登录 `app.contextual.ai` 中的 tenant。
2. 点击 "API Keys"。
3. 点击 "Create API Key"。
4. 复制该 key，并在提示时粘贴到 app 侧边栏。

## 如何运行

1. 克隆仓库并进入 app 文件夹：
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/rag_tutorials/contextualai_rag_agent
```

2. 创建并激活虚拟环境。
3. 安装依赖：
```bash
pip install -r requirements.txt
```
4. 启动 app：
```bash
streamlit run contextualai_rag_agent.py
```

## 使用方式

1) 在侧边栏粘贴你的 Contextual AI API key。如果你已有 Agent ID 和/或 Datastore ID，也可以选择提供。

2) 如有需要，创建新的 datastore。上传 PDF 或文本文件进行摄取。app 会等待文档处理完成。

3) 创建一个链接到 datastore 的新智能体（或使用已有智能体）。

4) 在聊天输入框中提问。响应由你的 Contextual AI 智能体生成。

5) 可选高级功能：
   - Agent Settings：通过 UI 更新智能体 system prompt。
   - Debug & Evaluation：切换 retrieval info 以查看归因；使用自定义 rubric 对上一条答案运行 LMUnit evaluation。

## 配置说明

- 如果你使用的是非美国云实例，请在侧边栏设置 Base URL（例如 `http://api.contextual.ai/v1`）。app 会对所有 API 调用使用该 base URL，包括 readiness polling。
- 检索可视化使用 `agents.query.retrieval_info` 获取 base64 页面图像并直接显示。
- LMUnit evaluation 使用 `lmunit.create` 根据你的 rubric 对上一条答案评分。
