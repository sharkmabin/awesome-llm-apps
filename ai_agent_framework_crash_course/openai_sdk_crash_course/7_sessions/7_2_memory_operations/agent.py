from agents import Agent, Runner, SQLiteSession

# Create agent for memory operations demonstrations
root_agent = Agent(
    name="Memory Operations Agent", 
    instructions="""
    You are a helpful assistant demonstrating session memory operations.
    
    Remember previous conversation context and reference it when relevant.
    Reply concisely but show understanding of conversation history.
    """
)

# Example 1: Basic memory operations - get_items()
async def basic_memory_operations():
    """Demonstrates get_items, add_items, and session inspection from OpenAI SDK docs"""
    
    session = SQLiteSession("memory_demo", "operations.db")
    
    print("=== 基本内存操作 ===")
    
    # Start conversation
    result = await Runner.run(root_agent, "Hello, my favorite color is blue.", session=session)
    print(f"智能体响应: {result.final_output}")
    
    # Demonstrate get_items() - retrieve conversation history
    items = await session.get_items()
    print(f"\n📋 会话内存检查 (get_items())：")
    print(f"   会话中总项目数: {len(items)}")
    for i, item in enumerate(items, 1):
        content_preview = item['content'][:50] + "..." if len(item['content']) > 50 else item['content']
        print(f"   {i}. [{item['role']}]: {content_preview}")
    
    # Demonstrate add_items() - manually add conversation items
    print(f"\n➕ 添加自定义项目（add_items()）：")
    custom_items = [
        {"role": "user", "content": "I also love hiking and photography."},
        {"role": "assistant", "content": "Wonderful! Blue, hiking, and photography - I'll remember these interests."}
    ]
    await session.add_items(custom_items)
    
    updated_items = await session.get_items()
    print(f"   手动添加后的项目: {len(updated_items)} (原为 {len(items)})")
    
    # Continue conversation with enriched context
    result = await Runner.run(root_agent, "What hobbies do I have?", session=session)
    print(f"\n🤖 带有丰富上下文的智能体: {result.final_output}")
    
    return session

# Example 2: Using pop_item() for corrections (from OpenAI SDK docs)
async def conversation_corrections():
    """Demonstrates using pop_item to correct or undo conversation turns"""
    
    session = SQLiteSession("correction_demo", "corrections.db")
    
    print("\n=== 与 pop_item() 的对话修正 ===")
    
    # Initial question with wrong math
    result = await Runner.run(root_agent, "What's 2 + 2?", session=session)
    print(f"❓ 原始问题：2 加 2 等于多少？")
    print(f"🤖 智能体回答：{result.final_output}")
    
    print(f"\n📊 纠正前的项目数: {len(await session.get_items())}")
    
    # User wants to correct their question using pop_item()
    print(f"\n🔄 正在使用 pop_item() 纠正对话...")
    
    # Remove assistant's response using pop_item()
    assistant_item = await session.pop_item()
    if assistant_item:
        print(f"   ↩️  已删除助手响应: {assistant_item['content'][:50]}...")
    
    # Remove user's original question using pop_item()
    user_item = await session.pop_item()
    if user_item:
        print(f"   ↩️  已删除用户问题: {user_item['content']}")
    
    print(f"📊 纠正后的项目: {len(await session.get_items())}")
    
    # Ask corrected question
    result = await Runner.run(root_agent, "What's 2 + 3?", session=session)
    print(f"\n✅ 纠正后的问题：2 + 3 等于多少？")
    print(f"🤖 新答案：{result.final_output}")
    
    return session

# Example 3: clear_session() for session reset (from OpenAI SDK docs)
async def session_management():
    """Demonstrates clear_session() and session lifecycle management"""
    
    session = SQLiteSession("management_demo", "management.db")
    
    print("\n=== 使用 clear_session() 的会话管理 ===")
    
    # Build up conversation history
    print("🏗️ 正在构建对话历史...")
    await Runner.run(root_agent, "I work as a teacher.", session=session)
    await Runner.run(root_agent, "I teach mathematics.", session=session) 
    await Runner.run(root_agent, "I love solving puzzles.", session=session)
    
    items_before = await session.get_items()
    print(f"📊 清除前会话包含 {len(items_before)} 个项目")
    
    # Test agent memory before clearing
    result = await Runner.run(root_agent, "What do I do for work?", session=session)
    print(f"🤖 智能体记住：{result.final_output}")
    
    # Demonstrate clear_session() - removes all conversation history
    print(f"\n🧹 正在使用 clear_session() 清除会话...")
    await session.clear_session()
    
    items_after = await session.get_items()
    print(f"📊 清除后会话包含 {len(items_after)} 个项目")
    
    # Test fresh conversation after clearing
    result = await Runner.run(root_agent, "Do you know anything about me?", session=session)
    print(f"🤖 新鲜对话（无记忆）：{result.final_output}")
    
    return session

# Example 4: Advanced memory inspection with get_items(limit)
async def memory_inspection():
    """Demonstrates get_items with limit parameter and detailed memory analysis"""
    
    session = SQLiteSession("inspection_demo", "inspection.db")
    
    print("\n=== 高级内存检查 ===")
    
    # Build longer conversation for inspection
    conversation_items = [
        "Hello, I'm learning about AI.",
        "What is machine learning?",
        "How does deep learning work?", 
        "What's the difference between AI and ML?",
        "Can you explain neural networks?"
    ]
    
    print("🏗️ 正在构建扩展对话...")
    for item in conversation_items:
        await Runner.run(root_agent, item, session=session)
    
    # Demonstrate get_items() with limit parameter (from SDK docs)
    print(f"\n🔍 使用 get_items(limit=3) 进行内存检查：")
    recent_items = await session.get_items(limit=3)
    print(f"   最后 3 个项目（完整对话中）:")
    for i, item in enumerate(recent_items, 1):
        content_preview = item['content'][:60] + "..." if len(item['content']) > 60 else item['content']
        print(f"   {i}. [{item['role']}]: {content_preview}")
    
    # Compare with full conversation
    all_items = await session.get_items()
    print(f"\n📊 完整对话分析：")
    print(f"   会话中总项目数: {len(all_items)}")
    print(f"   最近获取的项目: {len(recent_items)}")
    
    # Count items by role
    user_items = [item for item in all_items if item['role'] == 'user']
    assistant_items = [item for item in all_items if item['role'] == 'assistant']
    print(f"   用户消息: {len(user_items)}")
    print(f"   助手响应: {len(assistant_items)}")
    
    return session

# Main execution function
async def main():
    """Run all memory operations examples"""
    import asyncio
    
    print("🧠 OpenAI Agents SDK - 内存操作示例")
    print("=" * 60)
    
    await basic_memory_operations()
    await conversation_corrections()
    await session_management()
    await memory_inspection()
    
    print("\n✅ 所有内存操作示例已完成！")
    print("演示的关键操作：")
    print("  • get_items() - 获取对话历史")
    print("  • add_items() - 手动添加对话项")
    print("  • pop_item() - 移除最后一项以进行修正")
    print("  • clear_session() - 重置对话历史")
    print("  • get_items(limit=N) - 仅获取最近的项目")

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
