from agents import Agent, Runner, handoff, RunContextWrapper
from agents.extensions import handoff_filters
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
from pydantic import BaseModel
import asyncio

# Define structured input for escalation handoff
class EscalationData(BaseModel):
    reason: str
    priority: str
    customer_id: str

# Create specialized agents
escalation_agent = Agent(
    name="Escalation Agent",
    instructions=f"""{RECOMMENDED_PROMPT_PREFIX}
    You handle escalated customer issues. You have access to additional tools and authority
    to resolve complex problems that first-level support cannot handle.
    """
)

# Callback function for escalation tracking
async def on_escalation_handoff(ctx: RunContextWrapper[None], input_data: EscalationData):
    """Callback executed when escalation handoff is triggered"""
    print(f"🚨 升级警告：")
    print(f"   原因: {input_data.reason}")
    print(f"   优先级: {input_data.priority}")
    print(f"   客户 ID: {input_data.customer_id}")

# Create advanced handoff with custom configuration
escalation_handoff = handoff(
    agent=escalation_agent,
    tool_name_override="escalate_to_manager",
    tool_description_override="Escalate complex issues that require manager intervention",
    on_handoff=on_escalation_handoff,
    input_type=EscalationData  # Structured input required
)

# Advanced triage agent
root_agent = Agent(
    name="Advanced Triage Agent",
    instructions=f"""{RECOMMENDED_PROMPT_PREFIX}
    You are an advanced customer service agent with escalation capabilities.
    
    Handle most issues yourself, but use escalations for:
    - Angry customers or complex complaints
    - Issues requiring refunds > $100
    - Technical problems you cannot resolve
    
    When escalating, provide reason, priority (low/medium/high), and customer_id.
    """,
    handoffs=[escalation_handoff]
)

# Example usage
async def main():
    print("⚡ OpenAI Agents SDK - 高级交接")
    print("=" * 50)
    
    # Test escalation with structured input
    print("=== 带结构化输入的升级处理 ===")
    result = await Runner.run(
        root_agent,
        """I am absolutely furious! Your service has been down for 3 days and I've lost thousands 
        of dollars in business. I want a full refund of my annual subscription ($299) and 
        compensation for my losses. My customer ID is CUST-789123."""
    )
    print(f"响应: {result.final_output}")
    
    print("\n✅ 高级交接教程完成！")

if __name__ == "__main__":
    asyncio.run(main())
