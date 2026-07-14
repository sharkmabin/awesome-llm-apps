import asyncio
import json
import os
import sys
import uuid
from textwrap import dedent
from agno.agent import Agent 
from agno.models.openai import OpenAIChat
from agno.tools.mcp import MCPTools 
from agno.db.sqlite import SqliteDb
from mcp import StdioServerParameters
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

NOTION_TOKEN = os.getenv("NOTION_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

async def main():
    print("\n========================================")
    print("      Notion MCP 终端智能体")
    print("========================================\n")
    
    # Get configuration from environment or use defaults
    notion_token = NOTION_TOKEN
    openai_api_key = OPENAI_API_KEY
    
    # Prompt for page ID first
    page_id = None
    if len(sys.argv) > 1:
        # Use command-line argument if provided
        page_id = sys.argv[1]
        print(f"使用命令行提供的页面ID: {page_id}")
    else:
        # Ask the user for the page ID
        print("请输您的 Notion 页面 ID：")
        print("（您可以在页面 URL 中找到此信息，例如 https://www.notion.so/workspace/Your-Page-1f5b8a8ba283...）")
        print("ID 是最后一个连字符之后、任何查询参数之前的那部分")
        
        user_input = input("> ")
        
        # If user input is empty, prompt again
        if user_input.strip():
            page_id = user_input.strip()
            print(f"使用提供的页面ID: {page_id}")
        else:
            print("❌ 错误：需要页面 ID。请提供 Notion 页面 ID。")
            return
    
    # Generate unique user and session IDs for this terminal session
    user_id = f"user_{uuid.uuid4().hex[:8]}"
    session_id = f"session_{uuid.uuid4().hex[:8]}"
    print(f"用户ID: {user_id}")
    print(f"会话ID: {session_id}")
    
    print("\n正在连接到 Notion MCP 服务器...\n")
    
    # Configure the MCP Tools
    server_params = StdioServerParameters(
        command="npx",
        args=["-y", "@notionhq/notion-mcp-server"],
        env={
            "OPENAPI_MCP_HEADERS": json.dumps(
                {"Authorization": f"Bearer {notion_token}", "Notion-Version": "2022-06-28"}
            )
        }
    )
    
    # Start the MCP Tools session
    async with MCPTools(server_params=server_params) as mcp_tools:
        print("已成功连接到 Notion MCP 服务器！")
        db = SqliteDb(db_file="agno.db") # SQLite DB for memory
        # Create the agent
        agent = Agent(
            name="NotionDocsAgent",
            model=OpenAIChat(id="gpt-4o", api_key=openai_api_key),
            tools=[mcp_tools],
            description="Agent to query and modify Notion docs via MCP",
            instructions=dedent(f"""
                You are an expert Notion assistant that helps users interact with their Notion pages.
                
                IMPORTANT INSTRUCTIONS:
                1. You have direct access to Notion documents through MCP tools - make full use of them.
                2. ALWAYS use the page ID: {page_id} for all operations unless the user explicitly provides another ID.
                3. When asked to update, read, or search pages, ALWAYS use the appropriate MCP tool calls.
                4. Be proactive in suggesting actions users can take with their Notion documents.
                5. When making changes, explain what you did and confirm the changes were made.
                6. If a tool call fails, explain the issue and suggest alternatives.
                
                Example tasks you can help with:
                - Reading page content
                - Searching for specific information
                - Adding new content or updating existing content
                - Creating lists, tables, and other Notion blocks
                - Explaining page structure
                - Adding comments to specific blocks
                
                The user's current page ID is: {page_id}
            """),
            markdown=True,
            retries=3,
            db=db,
            enable_user_memories=True, # This enables Memory for the Agent
            add_history_to_context=True,  # Include conversation history
            num_history_runs=5,  # Keep track of the last 5 interactions
        )
        
        print("\n\nNotion MCP 智能体已就绪！开始与你的 Notion 页面聊天吧.\n")
        print("输入 'exit' 或 'quit' 结束对话.\n")
        
        # Start interactive CLI session with memory and proper session management
        await agent.acli_app(
            user_id=user_id,
            session_id=session_id,
            user="You",
            emoji="🤖",
            stream=True,
            markdown=True,
            exit_on=["exit", "quit", "bye", "goodbye"]
        )

if __name__ == "__main__":
    asyncio.run(main())