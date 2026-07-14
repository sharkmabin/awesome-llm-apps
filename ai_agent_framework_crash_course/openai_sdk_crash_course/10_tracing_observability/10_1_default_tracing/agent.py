from agents import Agent, Runner
import asyncio

# Create agent for tracing demonstrations
root_agent = Agent(
    name="Tracing Demo Agent",
    instructions="""
    You are a helpful assistant demonstrating tracing capabilities.
    
    Respond concisely but perform actions that generate interesting trace data.
    """
)

# Example 1: Basic automatic tracing
async def basic_automatic_tracing():
    """Demonstrates default tracing that happens automatically"""
    
    print("=== 基本自动追踪 ===")
    print("追踪默认启用 - 无需设置！")
    print("在以下位置查看追踪记录：https://platform.openai.com/traces")
    
    # Single agent run - creates one trace automatically
    result = await Runner.run(
        root_agent,
        "Explain what tracing means in software development."
    )
    
    print(f"响应: {result.final_output}")
    print(f"追踪 ID: {result.run_id}")  # Each run gets a unique ID
    print("查看 OpenAI Traces 仪表板以查看此执行！")
    
    return result

# Example 2: Multiple runs create separate traces
async def multiple_separate_traces():
    """Shows how separate runs create individual traces"""
    
    print("\n=== 多个独立追踪 ===")
    print("每次 Runner.run() 调用都会创建一个独立的追踪")
    
    # First trace
    result1 = await Runner.run(
        root_agent,
        "What are the benefits of monitoring software?"
    )
    print(f"追踪 1 ID: {result1.run_id}")
    
    # Second trace (separate from first)
    result2 = await Runner.run(
        root_agent,
        "How do you debug performance issues?"
    )
    print(f"追踪 2 ID: {result2.run_id}")
    
    print("创建了两个独立的追踪 - 每个都有自己的工作流视图")
    
    return result1, result2

# Example 3: Understanding trace structure
async def trace_structure_demo():
    """Demonstrates what gets captured in traces"""
    
    print("\n=== 跟踪结构演示 ===")
    print("每个追踪自动捕获：")
    print("• 大语言模型生成（输入/输出）")
    print("• 执行时间和性能")
    print("• 任何错误或异常")
    print("• 元数据和上下文")
    
    # Create a run that will generate rich trace data
    result = await Runner.run(
        root_agent,
        "List 3 key components of observability and explain each briefly."
    )
    
    print(f"响应生成: {len(result.final_output)} 个字符")
    print(f"追踪包含运行的丰富数据: {result.run_id}")
    
    # Show what type of information is captured
    print("\n在跟踪仪表板中，您将看到：")
    print("1. 工作流程时间线和持续时间")
    print("2. 大语言模型生成详情（模型、令牌等）")
    print("3. 输入/输出内容和元数据")
    print("4. 性能指标和执行流程")
    
    return result

# Example 4: Tracing configuration options
async def tracing_configuration():
    """Shows how to configure tracing behavior"""
    
    print("\n=== 跟踪配置 ===")
    
    # Example of disabling tracing for specific run
    from agents.run import RunConfig
    
    print("正在运行且禁用追踪...")
    result_no_trace = await Runner.run(
        root_agent,
        "This run won't be traced.",
        run_config=RunConfig(tracing_disabled=True)
    )
    
    print(f"运行完成，未启用追踪：{result_no_trace.run_id}")
    print("（此运行不会显示在追踪仪表板中）")
    
    print("\n正在使用普通追踪模式运行...")
    result_with_trace = await Runner.run(
        root_agent,
        "This run will be traced normally."
    )
    
    print(f"运行完成，启用追踪：{result_with_trace.run_id}")
    print("（此运行将显示在追踪仪表板中）")
    
    return result_no_trace, result_with_trace

# Main execution
async def main():
    print("🔍 OpenAI Agents SDK - 跟踪基础")
    print("=" * 50)
    
    await basic_automatic_tracing()
    await multiple_separate_traces()
    await trace_structure_demo()
    await tracing_configuration()
    
    print("\n✅ 跟踪教程完成！")
    print("访问 https://platform.openai.com/traces 以探索您的追踪记录")

if __name__ == "__main__":
    asyncio.run(main())
