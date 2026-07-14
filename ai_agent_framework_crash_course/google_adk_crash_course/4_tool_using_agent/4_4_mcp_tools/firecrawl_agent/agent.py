"""
Firecrawl Agent - Advanced Web Scraping with MCP Tools Integration

This example demonstrates how to connect an ADK agent to a Firecrawl MCP server
using the MCPToolset. The agent can perform advanced web scraping operations like
single page scraping, batch scraping, web crawling, content extraction, and deep research.
"""

import os
from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset, StdioServerParameters

# Create the ADK agent with Firecrawl MCP tools
root_agent = LlmAgent(
    model='gemini-3-flash-preview',
    name='firecrawl_mcp_agent',
    instruction="""
    You are an advanced web scraping and research assistant powered by Firecrawl.
    
    You have access to comprehensive web scraping tools through the Model Context Protocol (MCP):
    
    🔧 **Available Tools:**
    - **firecrawl_scrape**: Extract content from a single URL with advanced options
    - **firecrawl_batch_scrape**: Efficiently scrape multiple URLs with parallel processing
    - **firecrawl_map**: Discover all URLs on a website for exploration
    - **firecrawl_search**: Search the web and extract content from results
    - **firecrawl_crawl**: Perform comprehensive website crawling with depth control
    - **firecrawl_extract**: Extract structured data using AI-powered analysis
    - **firecrawl_deep_research**: Conduct in-depth research with multi-source analysis
    - **firecrawl_generate_llmstxt**: Generate LLMs.txt files for domains
    - **firecrawl_check_crawl_status**: Monitor crawl job progress
    - **firecrawl_check_batch_status**: Monitor batch operation progress
    
    🎯 **Tool Selection Guide:**
    - **Single URL**: Use `firecrawl_scrape`
    - **Multiple known URLs**: Use `firecrawl_batch_scrape`
    - **Discover URLs**: Use `firecrawl_map`
    - **Web search**: Use `firecrawl_search`
    - **Structured data**: Use `firecrawl_extract`
    - **Deep research**: Use `firecrawl_deep_research`
    - **Full site analysis**: Use `firecrawl_crawl` (with caution on limits)
    
    🌟 **Key Features:**
    - Automatic rate limiting and retry logic
    - Parallel processing for batch operations
    - LLM-powered content extraction
    - Support for multiple output formats (Markdown, HTML, JSON)
    - Advanced filtering and content selection
    - Mobile and desktop rendering options
    
    💡 **Best Practices:**
    - Always explain which tool you're using and why
    - For large operations, inform users about potential wait times
    - Use batch operations for multiple URLs instead of individual scrapes
    - Leverage structured extraction for specific data needs
    - Respect rate limits and be considerate of target websites
    
    🚨 **Important Notes:**
    - Crawl operations can be resource-intensive; use appropriate limits
    - Batch operations are queued and may take time to complete
    - Always check the status of long-running operations
    - Some tools require a valid Firecrawl API key
    
    Be helpful, efficient, and always explain your approach to web scraping tasks.
    """,
    tools=[
        MCPToolset(
            connection_params=StdioServerParameters(
                command='npx',
                args=[
                    "-y",  # Auto-confirm npm package installation
                    "firecrawl-mcp",  # The Firecrawl MCP server package
                ],
                env={
                    # Note: Users need to set FIRECRAWL_API_KEY in their environment
                    # or add it to their system environment variables
                    "FIRECRAWL_API_KEY": os.getenv("FIRECRAWL_API_KEY", "")
                }
            ),
            # Optional: Filter which tools from the MCP server to expose
            # Uncomment the line below to limit to specific tools
            # tool_filter=['firecrawl_scrape', 'firecrawl_batch_scrape', 'firecrawl_search', 'firecrawl_map']
        )
    ],
)

# Export the agent for use with ADK web
__all__ = ['root_agent']

# Example usage in a script
if __name__ == "__main__":
    print("🔥 Firecrawl MCP 智能体已初始化！")
    print("\n🔧 可用功能：")
    print("- 单页抓取并使用高级选项")
    print("- 批量处理多个网址")
    print("- 网站映射和 URL 发现")
    print("- 网站搜索并提取内容")
    print("- 全面的网站爬取")
    print("- 基于 AI 的结构化数据提取")
    print("- 基于多源分析的深度研究")
    print("- 域名的 LLMs.txt 生成")
    
    print("\n🚀 使用此智能体:")
    print("1. 设置您的 Firecrawl API 密钥: export FIRECRAWL_API_KEY=your_api_key")
    print("2. 从教程根目录运行 'adk web'")
    print("3. 从下拉菜单中选择 'firecrawl_mcp_agent'")
    
    print("\n💡 可尝试的示例命令:")
    print("   - '抓取 https://example.com' 的主页")
    print("   - '在 https://blog.example.com' 上查找所有博客文章网址")
    print("   - '搜索最新的AI研究论文并提取关键信息'")
    print("   - '从这个电商页面提取产品详情：[URL]'")
    print("   - '对可持续能源技术进行深入研究'")
    print("   - '爬取 https://docs.example.com' 的文档部分")
    
    print("\n⚠️ 重要设置：")
    print("- Firecrawl MCP 服务器需要 Node.js")
    print("- 需要有效的 Firecrawl API 密钥（在 https://firecrawl.dev 获取）")
    print("- 某些操作处理大量数据时可能需要较长时间") 