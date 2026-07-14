import asyncio
from agents import function_tool
from agents.realtime import RealtimeAgent, RealtimeRunner, realtime_handoff

"""
Basic realtime voice agent example using OpenAI's Realtime API.
Run it via: python agent.py

This demonstrates the core realtime components from the official guide:
https://openai.github.io/openai-agents-python/realtime/guide/

Core Components:
1. RealtimeAgent - Agent with instructions, tools, and handoffs
2. RealtimeRunner - Manages configuration and sessions
3. RealtimeSession - Single conversation session
4. Event handling - Process audio, transcripts, and tool calls
"""

# Basic function tool
@function_tool
def get_weather(city: str) -> str:
    """Get current weather for a city."""
    print(f"[调试] get_weather 被调用，城市: {city}")
    return f"The weather in {city} is sunny, 72°F"

@function_tool
def book_appointment(date: str, time: str, service: str) -> str:
    """Book an appointment."""
    print(f"[调试] book_appointment 被调用: {service} 于 {date} {time}")
    return f"Appointment booked for {service} on {date} at {time}"

# Specialized agent for handoffs
billing_agent = RealtimeAgent(
    name="Billing Support",
    instructions="You specialize in billing and payment issues.",
)

# Main realtime agent
agent = RealtimeAgent(
    name="Assistant",
    instructions="You are a helpful voice assistant. Keep responses brief and conversational.",
    tools=[get_weather, book_appointment],
    handoffs=[
        realtime_handoff(billing_agent, tool_description="Transfer to billing support")
    ]
)

async def main():
    """Basic realtime session example"""
    
    print("🎙️ 基础实时语音智能体")
    print("=" * 40)
    
    # Set up the runner with basic configuration
    runner = RealtimeRunner(
        starting_agent=agent,
        config={
            "model_settings": {
                "model_name": "gpt-4o-realtime-preview",
                "voice": "alloy",
                "modalities": ["text", "audio"],
                "input_audio_transcription": {
                    "model": "whisper-1"
                },
                "turn_detection": {
                    "type": "server_vad",
                    "threshold": 0.5,
                    "silence_duration_ms": 200
                }
            }
        }
    )
    
    # Start the session
    print("正在启动实时会话...")
    session = await runner.run()
    
    print("会话已开始！自然地说话——智能体将实时响应。")
    print("尝试：'巴黎天气如何？' 或 '预订明天下午2点的预约'")
    print("按 Ctrl+C 结束")
    print("-" * 40)
    
    # Handle session events
    async with session:
        try:
            async for event in session:
                # Handle key event types
                if event.type == "response.audio_transcript.done":
                    print(f"🤖 助手：{event.transcript}")
                    
                elif event.type == "conversation.item.input_audio_transcription.completed":
                    print(f"👤 用户: {event.transcript}")
                    
                elif event.type == "response.function_call_arguments.done":
                    print(f"🔧 调用工具：{event.name}")
                    
                elif event.type == "error":
                    print(f"❌ 错误: {event.error}")
                    break
                    
        except KeyboardInterrupt:
            print("\n⏹️ 会话结束")

if __name__ == "__main__":
    asyncio.run(main())
