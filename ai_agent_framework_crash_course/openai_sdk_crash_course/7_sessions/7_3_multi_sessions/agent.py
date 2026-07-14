from agents import Agent, Runner, SQLiteSession

# Create agents for multi-session demonstrations
support_agent = Agent(
    name="Support Agent",
    instructions="You are a customer support representative. Help with account and technical issues."
)

sales_agent = Agent(
    name="Sales Agent", 
    instructions="You are a sales representative. Help with product information and purchases."
)

# Example 1: Different users with separate sessions
async def multi_user_sessions():
    """Demonstrates separate sessions for different users"""
    
    print("=== 多用户会话 ===")
    
    # Create separate sessions for different users
    alice_session = SQLiteSession("user_alice", "multi_user.db")
    bob_session = SQLiteSession("user_bob", "multi_user.db")
    
    # Alice's conversation
    print("爱丽丝的对话：")
    result = await Runner.run(support_agent, "I forgot my password", session=alice_session)
    print(f"爱丽丝：我忘记密码了")
    print(f"支持: {result.final_output}")
    
    result = await Runner.run(support_agent, "My email is alice@example.com", session=alice_session)
    print(f"爱丽丝：我的邮箱是 alice@example.com")
    print(f"支持: {result.final_output}")
    
    # Bob's separate conversation
    print("\n鲍勃的对话：")
    result = await Runner.run(support_agent, "My app keeps crashing", session=bob_session)
    print(f"鲍勃：我的应用程序频繁崩溃") 
    print(f"支持: {result.final_output}")
    
    # Alice continues her conversation (agent remembers her context)
    print("\n爱丽丝继续：")
    result = await Runner.run(support_agent, "Did you find my account?", session=alice_session)
    print(f"爱丽丝：你找到我的账户了吗？")
    print(f"支持: {result.final_output}")
    
    return alice_session, bob_session

# Example 2: Different conversation contexts
async def context_based_sessions():
    """Demonstrates sessions for different conversation contexts"""
    
    print("\n=== 基于上下文的会话 ===")
    
    # Different conversation contexts
    support_session = SQLiteSession("support_ticket_123", "contexts.db")
    sales_session = SQLiteSession("sales_inquiry_456", "contexts.db")
    
    # Support conversation
    print("支持上下文:")
    result = await Runner.run(support_agent, "I can't access my premium features", session=support_session)
    print(f"客户：我无法访问我的高级功能")
    print(f"支持: {result.final_output}")
    
    # Sales conversation
    print("\n销售背景：")
    result = await Runner.run(sales_agent, "What premium features do you offer?", session=sales_session)
    print(f"潜在客户：你们提供哪些高级功能？")
    print(f"销售：{result.final_output}")
    
    # Continue support conversation
    print("\n返回支持：")
    result = await Runner.run(support_agent, "I'm on the premium plan", session=support_session)
    print(f"客户：我使用高级计划")
    print(f"支持: {result.final_output}")
    
    return support_session, sales_session

# Example 3: Shared session across different agents
async def shared_session_agents():
    """Demonstrates how different agents can share the same session"""
    
    print("\n=== 智能体间的共享会话 ===")
    
    # Shared session for customer handoff scenario
    shared_session = SQLiteSession("customer_handoff", "shared.db")
    
    # Start with sales agent
    print("启动销售智能体：")
    result = await Runner.run(
        sales_agent, 
        "I'm interested in your premium plan but have technical questions.",
        session=shared_session
    )
    print(f"客户：我对你们的高级计划感兴趣，但有技术问题。")
    print(f"销售：{result.final_output}")
    
    # Handoff to support agent (same session, so context is preserved)
    print("\n转接至支持智能体：")
    result = await Runner.run(
        support_agent,
        "Can you help me understand the technical requirements?", 
        session=shared_session
    )
    print(f"客户：你能帮我理解技术要求吗？")
    print(f"支持: {result.final_output}")
    
    # Back to sales for closing
    print("\n返回销售智能体：")
    result = await Runner.run(
        sales_agent,
        "Thanks for the technical info. How do I upgrade?",
        session=shared_session
    )
    print(f"客户：谢谢技术信息。我该如何升级？")
    print(f"销售：{result.final_output}")
    
    return shared_session

# Example 4: Session organization strategies
async def session_organization():
    """Demonstrates different session organization strategies"""
    
    print("\n=== 会话组织策略 ===")
    
    # Strategy 1: User-based with timestamps
    import datetime
    timestamp = datetime.datetime.now().strftime("%Y%m%d")
    user_daily_session = SQLiteSession(f"user_123_{timestamp}", "daily_sessions.db")
    
    # Strategy 2: Feature-based sessions
    chat_session = SQLiteSession("chat_feature_user_123", "feature_sessions.db")
    support_session = SQLiteSession("support_feature_user_123", "feature_sessions.db")
    
    # Strategy 3: Thread-based sessions
    thread_session = SQLiteSession("thread_abc123", "thread_sessions.db")
    
    # Demonstrate different approaches
    print("每日用户会话：")
    result = await Runner.run(support_agent, "Daily check-in", session=user_daily_session)
    print(f"响应: {result.final_output}")
    
    print("\n特定功能聊天：")
    result = await Runner.run(support_agent, "Chat feature question", session=chat_session)
    print(f"响应: {result.final_output}")
    
    print("\n基于线程的对话：")
    result = await Runner.run(support_agent, "Thread conversation", session=thread_session)
    print(f"响应: {result.final_output}")
    
    return user_daily_session, chat_session, thread_session
