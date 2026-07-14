# 📡 财报电话会议分析智能体

这是一个投资者级别的财报电话会议助手，可将任意 YouTube earnings call 转化为与播放同步的分析师工作区。粘贴会议 URL、观看视频，并让 ADK 智能体提取实时电话会议中容易错过的数字、语气变化、申报文件上下文和可能影响市场的意外信息。

它面向真实财报工作流构建：你不必事后阅读转录稿，而是可以在跟随管理层评论的同时使用智能体研究层，并让每条洞察都绑定到触发它的原文引用。

![📡 Earnings Call Analyst Agent architecture](assets/earnings-call-analyst-agent-architecture.png)

## 功能

### 智能体电话会议研究

- 从 YouTube metadata 和转录开头识别公司、ticker、财务周期和同行集合
- 使用 SEC filings 和当前市场上下文构建研究包
- 使用带 Google Search grounding 的 ADK news agent 获取当前市场上下文
- 隐藏未解析上下文，而不是显示空研究面板

### 基于引用锚定的信号检测

- 仅在转录稿包含真实投资者信号时创建分析师卡片
- 将每张卡片锚定到触发它的精确引用和时间戳
- 过滤问候语、安全港样板文字和泛泛的积极评论
- 当播放到电话会议中的相关时刻时展示卡片

### 财报情报卡片

- 标记财务指标、利润率压力、guidance 措辞、需求评论、定价、现金流和 capex 信号
- 在有证据时，将公司特定表述与同行或行业上下文分开
- 指出 CFO 的避险措辞、信心变化、防御性表达和异常具体的语言
- 仅在有助于澄清发现时添加紧凑表格或图表摘要

### 字幕和音频韧性

- 可用时使用 YouTube captions 获取精确时间戳
- 对无字幕视频回退到 ADK 驱动的音频转写
- 将生成的卡片重新对齐到最近的字幕片段，使视频和引用保持同步
- 让转录稿、研究包和分析师卡片绑定到同一来源时间线

## 如何开始？

该智能体位于 `advanced_ai_agents/single_agent_apps/earnings_call_analyst_agent`。

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/single_agent_apps/earnings_call_analyst_agent
```

2. 安装所需依赖：

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

3. 配置 Vertex AI 或 Gemini API key：

```bash
cp .env.example .env
```

对于 Vertex AI / Google Cloud auth：

```bash
GOOGLE_GENAI_USE_VERTEXAI=True
GOOGLE_CLOUD_PROJECT=your-google-cloud-project-id
GOOGLE_CLOUD_LOCATION=global
```

对于 Gemini API key auth：

```bash
GOOGLE_GENAI_USE_VERTEXAI=False
GOOGLE_API_KEY=your-google-api-key
```

4. 运行 FastAPI 应用：

```bash
PYTHONPATH=.. python -m uvicorn earnings_call_analyst_agent.live_demo.server:app --host 127.0.0.1 --port 4188
```

5. 打开应用：

```text
http://127.0.0.1:4188
```

粘贴 YouTube earnings call URL。应用会先构建研究包，然后随着视频播放到每条引用时展示分析师卡片。
