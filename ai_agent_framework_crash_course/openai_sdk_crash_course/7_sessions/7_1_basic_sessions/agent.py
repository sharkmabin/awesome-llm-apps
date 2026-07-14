from agents import Agent, Runner, SQLiteSession

# Create an agent for session demonstrations
root_agent = Agent(
    name="Session Demo Assistant",
    instructions="""
    You are a helpful assistant that demonstrates session memory.
    
    Remember previous conversation context and reference it when relevant.
    Reply concisely but show that you remember previous interactions.
    """
)

# Example 1: In-memory session (temporary)
async def in_memory_session_example():
    """Demonstrates in-memory SQLite session that doesn't persist"""
    
    # In-memory session - lost when process ends
    session = SQLiteSession("temp_conversation")
    
    print("=== 内存会话示例 ===")
    
    # First turn
    result = await Runner.run(
        root_agent,
        "My name is Alice and I live in San Francisco.",
        session=session
    )
    print(f"第1次转弯: {result.final_output}")
    
    # Second turn - agent remembers automatically
    result = await Runner.run(
        root_agent, 
        "What city do I live in?",
        session=session
    )
    print(f"第2次转弯: {result.final_output}")
    
    return session

# Example 2: Persistent session (survives restarts)
async def persistent_session_example():
    """Demonstrates persistent SQLite session that saves to file"""
    
    # Persistent session - saves to database file
    session = SQLiteSession("user_123", "conversation_history.db")
    
    print("\n=== 持久会话示例 ===")
    
    # First conversation
    result = await Runner.run(
        root_agent,
        "I'm a software developer working on AI projects.",
        session=session
    )
    print(f"第一条消息: {result.final_output}")
    
    # Second conversation - context preserved
    result = await Runner.run(
        root_agent,
        "What kind of work do I do?", 
        session=session
    )
    print(f"跟进：{result.final_output}")
    
    return session

# Example 3: Multi-turn conversation (mimicking OpenAI SDK docs example)
async def multi_turn_conversation():
    """Demonstrates extended conversation with automatic memory like SDK docs"""
    
    session = SQLiteSession("conversation_123", "conversations.db")
    
    print("\n=== 多轮对话（如 SDK 文档） ===")
    
    # Similar to the OpenAI SDK documentation example
    print("🌉 第一回合：")
    result = await Runner.run(root_agent, "What city is the Golden Gate Bridge in?", session=session)
    print(f"用户：金门大桥位于哪个城市？")
    print(f"助手: {result.final_output}")
    
    print("\n🏛️ 第二轮（智能体自动记忆）:")
    result = await Runner.run(root_agent, "What state is it in?", session=session) 
    print(f"用户：它在哪个州？")
    print(f"助手: {result.final_output}")
    
    print("\n👥 第三轮（延续上下文）:")
    result = await Runner.run(root_agent, "What's the population of that state?", session=session)
    print(f"用户：那个州的人口是多少？")
    print(f"助手: {result.final_output}")
    
    print("\n💡 注意智能体如何自动记住上下文！")
    print("   会话处理对话历史，无需手动 .to_input_list()")
    
    return session

# Example 4: Session comparison - with vs without sessions 
async def session_comparison():
    """Demonstrates the difference between using sessions vs no sessions"""
    
    print("\n=== 会话与无会话对比 ===")
    
    # Without session (no memory)
    print("🚫 无会话状态（无记忆）:")
    result1 = await Runner.run(root_agent, "My name is Alice")
    print(f"第1次转弯: {result1.final_output}")
    
    result2 = await Runner.run(root_agent, "What's my name?")
    print(f"第2次转弯: {result2.final_output}")
    print("   ↪️  智能体不记得 - 未使用会话")
    
    # With session (automatic memory)
    print(f"\n✅ 使用会话（自动记忆）：")
    session = SQLiteSession("comparison_demo", "comparison.db")
    
    result3 = await Runner.run(root_agent, "My name is Alice", session=session)
    print(f"第1次转弯: {result3.final_output}")
    
    result4 = await Runner.run(root_agent, "What's my name?", session=session)
    print(f"第2次转弯: {result4.final_output}")
    print("   ↪️  智能体记得 - 会话自动处理历史记录！")
    
    return session

# Main execution function
async def main():
    """Run all basic session examples"""
    print("🧠 OpenAI Agents SDK - 基本会话示例")
    print("=" * 60)
    
    await in_memory_session_example()
    await persistent_session_example()
    await multi_turn_conversation()
    await session_comparison()
    
    print("\n✅ 基本会话示例已完成！")
    print("演示的关键概念：")
    print("  • 内存会话：SQLiteSession('session_id')")
    print("  • 持久会话：SQLiteSession('session_id', 'file.db')")
    print("  • 自动记忆: 无需手动 .to_input_list()")
    print("  • 会话与无会话：内存对比")

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
