import asyncio
import random
import threading
import time

import numpy as np

from agents import Agent, function_tool
from agents.extensions.handoff_prompt import prompt_with_handoff_instructions
from agents.voice import (
    StreamedAudioInput,
    SingleAgentVoiceWorkflow,
    SingleAgentWorkflowCallbacks,
    VoicePipeline,
)

from .util import AudioPlayer, StreamedAudioRecorder, create_silence

"""
This is a streaming voice example that processes audio in real-time. Run it via:
`python -m ai_agent_framework_crash_course.openai_sdk_crash_course.11_voice.streamed.agent`

1. The pipeline continuously listens for audio input.
2. It automatically detects when you start and stop speaking.
3. The agent workflow processes speech in real-time.
4. The output is streamed back to you as audio.

This example demonstrates:
- Real-time speech detection and processing
- Streaming audio input and output
- Activity detection for turn-based conversation
- Interruption handling and turn management

Try examples like:
- Start speaking and the agent will respond when you finish
- Try multiple turns of conversation
- Test language handoffs with Spanish or French
"""


@function_tool
def get_weather(city: str) -> str:
    """Get the weather for a given city."""
    print(f"[调试] get_weather 被调用，城市: {city}")
    choices = ["sunny", "cloudy", "rainy", "snowy"]
    return f"The weather in {city} is {random.choice(choices)}."


@function_tool
def get_time() -> str:
    """Get the current time."""
    import datetime
    current_time = datetime.datetime.now().strftime("%I:%M %p")
    print(f"[调试] 调用 get_time，当前时间: {current_time}")
    return f"The current time is {current_time}."


@function_tool
def set_reminder(message: str, minutes: int = 5) -> str:
    """Set a simple reminder (demo function)."""
    print(f"[调试] set_reminder 被调用: '{message}' 在 {minutes} 分钟后")
    return f"Reminder set: '{message}' in {minutes} minutes. (This is a demo - no actual reminder will be triggered)"


@function_tool
def get_news_summary() -> str:
    """Get a brief news summary (demo function)."""
    print("[调试] get_news_summary 被调用")
    # Mock news items
    news_items = [
        "Technology stocks continue to rise amid AI developments",
        "Climate change summit reaches new international agreements",
        "Space exploration mission launches successfully",
        "New renewable energy projects announced globally"
    ]
    selected_news = random.choice(news_items)
    return f"Here's a news update: {selected_news}. This is a demo news summary."


spanish_agent = Agent(
    name="Spanish",
    handoff_description="A spanish speaking agent.",
    instructions=prompt_with_handoff_instructions(
        "You're speaking to a human in real-time, so be polite and concise. Speak in Spanish only. "
        "Help with weather, time, reminders, and news as needed. Keep responses brief for voice interaction."
    ),
    model="gpt-4o-mini",
    tools=[get_weather, get_time, set_reminder, get_news_summary]
)

french_agent = Agent(
    name="French", 
    handoff_description="A french speaking agent.",
    instructions=prompt_with_handoff_instructions(
        "You're speaking to a human in real-time, so be polite and concise. Speak in French only. "
        "Help with weather, time, reminders, and news as needed. Keep responses brief for voice interaction."
    ),
    model="gpt-4o-mini",
    tools=[get_weather, get_time, set_reminder, get_news_summary]
)

agent = Agent(
    name="Assistant",
    instructions=prompt_with_handoff_instructions(
        """You're speaking to a human in real-time voice conversation, so be polite and concise.
        
        You can help with:
        - Weather information for any city
        - Current time
        - Setting reminders (demo)
        - News summaries (demo)
        - General conversation
        
        Language handling:
        - If the user speaks in Spanish, handoff to the Spanish agent
        - If the user speaks in French, handoff to the French agent
        - Otherwise, respond in English
        
        Keep responses brief and conversational since this is a voice interface.
        Acknowledge when users switch topics or ask follow-up questions."""
    ),
    model="gpt-4o-mini",
    handoffs=[spanish_agent, french_agent],
    tools=[get_weather, get_time, set_reminder, get_news_summary],
)


class StreamingWorkflowCallbacks(SingleAgentWorkflowCallbacks):
    """Custom callbacks to monitor the streaming voice workflow."""
    
    def __init__(self):
        self.turn_count = 0
        self.start_time = time.time()
    
    def on_run(self, workflow: SingleAgentVoiceWorkflow, transcription: str) -> None:
        """Called when the workflow runs with a new transcription."""
        self.turn_count += 1
        print(f"\n[调试] 🎯 第 {self.turn_count} 轮 - 转录: '{transcription}'")
    
    def on_tool_call(self, tool_name: str, arguments: dict) -> None:
        """Called when a tool is about to be executed."""
        print(f"[调试] 🔧 工具调用: {tool_name} 传入参数: {arguments}")
    
    def on_handoff(self, from_agent: str, to_agent: str) -> None:
        """Called when a handoff occurs between agents."""
        print(f"[调试] 🔄 从 {from_agent} 转移至 {to_agent}")
    
    def on_turn_start(self) -> None:
        """Called when a new turn starts."""
        elapsed = time.time() - self.start_time
        print(f"[调试] ▶️ 轮次开始 (会话时间: {elapsed:.1f}秒)")
    
    def on_turn_end(self) -> None:
        """Called when a turn ends."""
        print(f"[调试] ⏹️ 通话结束")


class VoiceSessionManager:
    """Manages the voice session state and audio streams."""
    
    def __init__(self):
        self.is_running = False
        self.audio_player = None
        self.pipeline = None
        self.callbacks = StreamingWorkflowCallbacks()
        self._stop_event = threading.Event()
    
    async def start_session(self):
        """Start the voice session."""
        self.is_running = True
        self._stop_event.clear()
        
        # Create the voice pipeline
        self.pipeline = VoicePipeline(
            workflow=SingleAgentVoiceWorkflow(agent, callbacks=self.callbacks)
        )
        
        print("🎙️ 语音会话已开始。开始说话...")
        print("💡 提示：")
        print("   - 说话清晰，并在句子间停顿")
        print("   - 尝试询问天气、时间或设置提醒")
        print("   - 说点西班牙语或法语来测试语言切换")
        print("   - 按 Ctrl+C 结束会话")
        print()
        
        # Start audio recording and processing
        await self._run_streaming_session()
    
    async def _run_streaming_session(self):
        """Run the main streaming session loop."""
        with StreamedAudioRecorder() as recorder:
            with AudioPlayer() as player:
                self.audio_player = player
                
                # Create streamed audio input
                streamed_input = StreamedAudioInput()
                
                # Start the pipeline processing
                result = await self.pipeline.run(streamed_input)
                
                # Create tasks for audio input and output processing
                input_task = asyncio.create_task(self._process_audio_input(recorder, streamed_input))
                output_task = asyncio.create_task(self._process_audio_output(result))
                
                try:
                    # Run both tasks concurrently
                    await asyncio.gather(input_task, output_task)
                except asyncio.CancelledError:
                    print("\n🛑 会话已取消")
                finally:
                    # Cleanup
                    streamed_input.finish()
                    self.is_running = False
    
    async def _process_audio_input(self, recorder: StreamedAudioRecorder, streamed_input: StreamedAudioInput):
        """Process incoming audio from the microphone."""
        print("🎤 正在监听音频输入...")
        
        while self.is_running and not self._stop_event.is_set():
            if recorder.has_audio():
                audio_chunk = recorder.get_audio_chunk()
                if audio_chunk is not None:
                    # Push audio to the pipeline
                    streamed_input.push_audio(audio_chunk)
            
            # Small delay to prevent busy waiting
            await asyncio.sleep(0.01)
        
        print("⏹️ 音频输入处理已停止")
    
    async def _process_audio_output(self, result):
        """Process outgoing audio to the speakers."""
        print("🔊 准备播放音频回复...")
        
        audio_chunks_count = 0
        
        async for event in result.stream():
            if self._stop_event.is_set():
                break
                
            if event.type == "voice_stream_event_audio":
                if self.audio_player:
                    self.audio_player.add_audio(event.data)
                    audio_chunks_count += 1
                    
                    # Progress indicator for long responses
                    if audio_chunks_count % 20 == 0:
                        print(f"🎵 正在播放回应... ({audio_chunks_count} 块)")
            
            elif event.type == "voice_stream_event_lifecycle":
                if event.event == "turn_started":
                    print("🔄 AI 正在处理您的语音...")
                elif event.event == "turn_ended":
                    print("✅ AI 响应完成。您可以继续说话。")
                    # Add a small silence buffer between turns
                    if self.audio_player:
                        self.audio_player.add_audio(create_silence(0.5))
            
            elif event.type == "voice_stream_event_error":
                print(f"❌ 语音错误: {event.error}")
        
        print("⏹️ 音频输出处理已停止")
    
    def stop_session(self):
        """Stop the voice session."""
        self.is_running = False
        self._stop_event.set()
        print("\n🛑 正在停止语音会话...")


async def main():
    """Main function to run the streamed voice agent example."""
    print("🎙️ 流式语音智能体演示")
    print("=" * 50)
    print()
    
    session_manager = VoiceSessionManager()
    
    try:
        await session_manager.start_session()
    except KeyboardInterrupt:
        print("\n⏹️ 演示被用户中断。")
        session_manager.stop_session()
    except Exception as e:
        print(f"\n❌ 演示失败：{e}")
        import traceback
        traceback.print_exc()
    finally:
        print("\n👋 语音会话结束。感谢尝试演示！")


def show_streaming_features():
    """Display information about streaming voice features."""
    print("🌊 流式传输语音功能：")
    print("=" * 40)
    print()
    print("✨ 实时功能：")
    print("  • 连续音频输入处理")
    print("  • 自动语音活动检测")
    print("  • 实时智能体响应流式传输")
    print("  • 基于回合的对话管理")
    print()
    print("🔧 高级功能：")
    print("  • 多语言支持与智能体交接")
    print("  • 语音对话中的工具调用")
    print("  • 流式回调用于监控")
    print("  • 中断处理（通过生命周期事件）")
    print()
    print("🎯 尝试这些命令：")
    print("  • '巴黎的天气怎么样?'")
    print("  • '现在几点了?'")
    print("  • '设置提醒，10分钟后给妈妈打电话'")
    print("  • '给我一个新闻摘要'")
    print("  • 'Hola, ¿cómo estás?' (西班牙语)")
    print("  • 'Bonjour, comment ça va?' (法语)")
    print()


if __name__ == "__main__":
    print("🚀 OpenAI Agents SDK - 流式语音演示")
    print("=" * 60)
    
    # Show streaming features
    show_streaming_features()
    
    # Run the main demo
    asyncio.run(main())
