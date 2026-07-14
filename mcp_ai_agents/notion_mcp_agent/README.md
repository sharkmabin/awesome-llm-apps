# 📑 Notion MCP Agent

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-a-terminal-based-notion-agent-with-mcp)，通过详细的代码讲解、说明和最佳实践，学习如何从零构建它。**

这是一个基于终端的 Notion Agent，可通过 Notion MCP (Model Context Protocol) server 使用自然语言与你的 Notion 页面交互。

## 功能

- 通过命令行界面与 Notion 页面交互
- 对 Notion 页面执行 update、insert、retrieve 操作
- 创建并编辑 blocks、lists、tables 和其他 Notion 结构
- 向 blocks 添加 comments
- 搜索特定信息
- 记住对话上下文以支持多轮交互
- 提供会话管理以支持持久对话

## 前置条件

- Python 3.10+
- 具有管理员权限的 Notion 账号
- Notion Integration token
- OpenAI API key
- 默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。

## 安装

1. 克隆仓库
2. 安装所需的 Python 包：

```bash
pip install -r requirements.txt
```

3. 安装 Notion MCP server（运行应用时会自动完成）

## 设置 Notion Integration

### 创建 Notion Integration

1. 前往 [Notion Integrations](https://www.notion.so/my-integrations)
2. 点击 "New integration"
3. 为你的 integration 命名（例如 "Notion Assistant"）
4. 选择所需能力（Read & Write content）
5. 提交并复制你的 "Internal Integration Token"

### 将你的 Notion 页面分享给 Integration

1. 打开你的 Notion 页面
2. 点击页面右上角的三个点（⋮）
3. 在下拉菜单中选择 "Add connections"
4. 在搜索框中搜索你的 integration 名称
5. 点击你的 integration，将其添加到页面
6. 在出现的对话框中点击 "Confirm" 确认

或者，你也可以通过 "Share" 按钮分享：
1. 点击右上角的 "Share"
2. 在分享对话框中搜索你的 integration 名称（前面带 "@"）
3. 点击你的 integration 将其添加
4. 点击 "Invite" 授予它访问页面的权限

两种方法都会授予你的 integration 对该页面及其内容的完整访问权限。

### 查找你的 Notion Page ID

1. 在浏览器中打开你的 Notion 页面
2. 复制 URL，它看起来像这样：
   `https://www.notion.so/workspace/Your-Page-1f5b8a8ba283...`
3. ID 是最后一个短横线之后、任何查询参数之前的部分
   示例：`1f5b8a8bad058a7e39a6`

## 配置

你可以使用环境变量配置智能体：

- `NOTION_API_KEY`：你的 Notion Integration token
- `OPENAI_API_KEY`：你的 OpenAI API key
- `NOTION_PAGE_ID`：你的 Notion page ID

或者，你也可以直接在脚本中设置这些值。

## 使用

从命令行运行智能体：

```bash
python notion_mcp_agent.py
```

启动智能体时，它会提示你输入 Notion page ID。你可以：
1. 在提示符中输入 page ID
2. 不输入任何内容直接按 Enter，以使用默认 page ID（如果已设置）
3. 直接将 page ID 作为命令行参数提供（跳过提示符）：

```bash
python notion_mcp_agent.py your-page-id-here
```

### 对话流程

每次启动智能体时，它都会创建唯一的 user ID 和 session ID 来维护对话上下文。这让智能体能够记住先前交互，即使关闭并重启应用后也能继续连贯对话。

你可以随时输入 `exit`、`quit`、`bye` 或 `goodbye` 退出对话。

## 示例查询

- "What's on my Notion page?"
- "Add a new paragraph saying 'Meeting notes for today'"
- "Create a bullet list with three items: Apple, Banana, Orange"
- "Add a comment to the first paragraph saying 'This looks good!'"
- "Search for any mentions of meetings"
- "Summarize our conversation so far"
