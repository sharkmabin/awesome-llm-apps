# 📁 Filesystem 智能体 - MCP 集成

本示例演示如何使用 `MCPToolset` 将 ADK 智能体 连接到 **filesystem MCP server**。该 智能体 可以通过 Model Context Protocol 执行读取、写入和列出文件等文件操作。

## 🎯 本示例展示什么

- **MCP 服务器连接**：连接到 `@modelcontextprotocol/server-filesystem`
- **文件操作**：读取、写入、列出文件和目录
- **Stdio 通信**：使用标准输入/输出与本地 MCP 服务器通信
- **自动工具发现**：让 ADK 发现并使用可用的文件系统工具

## 🔧 工作原理

### MCP 服务器设置
该 智能体 连接到提供以下工具的 filesystem MCP server：
- `list_directory`：列出文件和文件夹
- `read_file`：读取文件内容
- `write_file`：向文件写入内容
- `create_directory`：创建新目录

### 连接流程
```python
MCPToolset(
    connection_params=StdioServerParameters(
        command='npx',
        args=['-y', '@modelcontextprotocol/server-filesystem', '/path/to/folder']
    )
)
```

## 🚀 开始使用

### 前置要求
1. **Node.js 和 npm**：filesystem MCP server 必需
2. **ADK 环境**：使用你的 Google AI API key 完成设置
3. **依赖**：从 `requirements.txt` 安装

### 运行 智能体

1. **进入 tutorials 根目录**：
   ```bash
   cd ai_agent_framework_crash_course/google_adk_tutorials/
   ```

2. **启动 ADK Web**：
   ```bash
   adk web
   ```

3. **选择 智能体**：从下拉菜单选择 `filesystem_mcp_agent`

4. **测试命令**：
   - "List files in the current directory"
   - "Read the contents of sample.txt"
   - "Create a new file called hello.txt with the content Hello World!"
   - "Show me all text files in the directory"

## 📝 示例对话

### 文件列表
```
User: List files in the current directory
Agent: I'll list the files in the current directory for you.
[Uses list_directory tool]
Found the following files:
- sample.txt
- hello.txt
```

### 文件读取
```
User: Read the contents of sample.txt
Agent: I'll read the contents of sample.txt for you.
[Uses read_file tool]
The file contains:
This is a sample file for the MCP filesystem agent demonstration.
You can read, write, and list files using MCP tools.
```

### 文件写入
```
User: Create a new file called notes.txt with the content "Meeting notes for today"
Agent: I'll create the file notes.txt with your specified content.
[Uses write_file tool]
Successfully created notes.txt with the content "Meeting notes for today".
```

## 🔧 代码结构

### 智能体 定义
```python
root_agent = LlmAgent(
    model='gemini-3-flash-preview',
    name='filesystem_mcp_agent',
    instruction="""
    You are a helpful filesystem assistant that can help users manage their files.
    You have access to filesystem tools through the Model Context Protocol (MCP).
    """,
    tools=[
        MCPToolset(
            connection_params=StdioServerParameters(
                command='npx',
                args=['-y', '@modelcontextprotocol/server-filesystem', DEMO_FOLDER]
            )
        )
    ]
)
```

### 演示环境
该 智能体 使用 智能体 文件的父目录进行演示：
- **位置**：filesystem_智能体 文件夹的父目录
- **示例文件**：包含演示内容的 `sample.txt`
- **工作目录**：MCP 服务器可访问，用于安全操作

## 🛠️ 可用工具

filesystem MCP server 会自动提供以下工具：

| 工具 | Description | Parameters |
|------|-------------|------------|
| `list_directory` | 列出文件和文件夹 | `path`（可选） |
| `read_file` | 读取文件内容 | `path`（必需） |
| `write_file` | 向文件写入内容 | `path`, `content` |
| `create_directory` | 创建新目录 | `path` |

## 🔍 高级用法

### 工具过滤
```python
MCPToolset(
    connection_params=StdioServerParameters(
        command='npx',
        args=['-y', '@modelcontextprotocol/server-filesystem', DEMO_FOLDER]
    ),
    tool_filter=['list_directory', 'read_file']  # Only expose specific tools
)
```

## 🚨 重要说明

- **安全性**：MCP 服务器只能访问指定目录
- **需要 Node.js**：filesystem server 通过 `npx` 运行
- **工作目录**：使用父目录，便于访问项目文件
- **错误处理**：智能体 会优雅地处理文件不存在和权限错误

## 🔍 故障排查

### 常见问题

1. **找不到 Node.js**：
   ```bash
   # Install Node.js
   # macOS: brew install node
   # Ubuntu: sudo apt install nodejs npm
   ```

2. **权限错误**：
   - 确保目录可写
   - 检查文件权限

3. **MCP 服务器未启动**：
   - 验证 Node.js 安装
   - 检查端口是否可用
   - 查看控制台日志

### 调试命令
```bash
# Test MCP server directly
npx @modelcontextprotocol/server-filesystem /path/to/folder

# Run with debug logging
adk web --debug
```

## 🔗 下一步

尝试本示例后：
1. **自定义目录**：将 `DEMO_FOLDER` 改为你偏好的位置
2. **添加更多工具**：探索其他 MCP 服务器
3. **尝试 Server 智能体**：学习创建自定义 MCP 服务器
4. **与工作流集成**：结合其他 ADK 功能

## 📚 相关文档

- **[ADK MCP 工具](https://google.github.io/adk-docs/tools/mcp-tools/)** - 官方文档
- **[MCP Filesystem Server](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem)** - 服务器详情
- **[Model Context Protocol](https://modelcontextprotocol.io/)** - 协议规范
