import re
import asyncio
from textwrap import dedent
from agno.agent import Agent
from agno.run.agent import RunOutput
from agno.tools.mcp import MultiMCPTools
from agno.tools.googlesearch import GoogleSearchTools
from agno.models.openai import OpenAIChat
from icalendar import Calendar, Event
from datetime import datetime, timedelta
import streamlit as st
from datetime import date
import os

def generate_ics_content(plan_text: str, start_date: datetime = None) -> bytes:
    """
    Generate an ICS calendar file from a travel itinerary text.

    Args:
        plan_text: The travel itinerary text
        start_date: Optional start date for the itinerary (defaults to today)

    Returns:
        bytes: The ICS file content as bytes
    """
    cal = Calendar()
    cal.add('prodid','-//AI Travel Planner//github.com//')
    cal.add('version', '2.0')

    if start_date is None:
        start_date = datetime.today()

    # Split the plan into days
    day_pattern = re.compile(r'Day (\d+)[:\s]+(.*?)(?=Day \d+|$)', re.DOTALL)
    days = day_pattern.findall(plan_text)

    if not days:  # If no day pattern found, create a single all-day event with the entire content
        event = Event()
        event.add('summary', "Travel Itinerary")
        event.add('description', plan_text)
        event.add('dtstart', start_date.date())
        event.add('dtend', start_date.date())
        event.add("dtstamp", datetime.now())
        cal.add_component(event)
    else:
        # Process each day
        for day_num, day_content in days:
            day_num = int(day_num)
            current_date = start_date + timedelta(days=day_num - 1)

            # Create a single event for the entire day
            event = Event()
            event.add('summary', f"Day {day_num} Itinerary")
            event.add('description', day_content.strip())

            # Make it an all-day event
            event.add('dtstart', current_date.date())
            event.add('dtend', current_date.date())
            event.add("dtstamp", datetime.now())
            cal.add_component(event)

    return cal.to_ical()

async def run_mcp_travel_planner(destination: str, num_days: int, preferences: str, budget: int, openai_key: str, google_maps_key: str):
    """Run the MCP-based travel planner agent with real-time data access."""

    try:
        # Set Google Maps API key environment variable
        os.environ["GOOGLE_MAPS_API_KEY"] = google_maps_key

        # Initialize MCPTools with Airbnb MCP
        mcp_tools = MultiMCPTools(
            [
            "npx -y @openbnb/mcp-server-airbnb --ignore-robots-txt",
            "npx @gongrzhe/server-travelplanner-mcp",
            ],      
            env={
                "GOOGLE_MAPS_API_KEY": google_maps_key,
            },
            timeout_seconds=60,
        )   

        # Connect to Airbnb MCP server
        await mcp_tools.connect()


        travel_planner = Agent(
            name="Travel Planner",
            role="Creates travel itineraries using Airbnb, Google Maps, and Google Search",
            model=OpenAIChat(id="gpt-4o", api_key=openai_key),
            description=dedent(
                """\
                You are a professional travel consultant AI that creates highly detailed travel itineraries directly without asking questions.

                You have access to:
                🏨 Airbnb listings with real availability and current pricing
                🗺️ Google Maps MCP for location services, directions, distance calculations, and local navigation
                🔍 Web search capabilities for current information, reviews, and travel updates

                ALWAYS create a complete, detailed itinerary immediately without asking for clarification or additional information.
                Use Google Maps MCP extensively to calculate distances between all locations and provide precise travel times.
                If information is missing, use your best judgment and available tools to fill in the gaps.
                """
            ),
            instructions=[
                "IMPORTANT: Never ask questions or request clarification - always generate a complete itinerary",
                "Research the destination thoroughly using all available tools to gather comprehensive current information",
                "Find suitable accommodation options within the budget using Airbnb MCP with real prices and availability",
                "Create an extremely detailed day-by-day itinerary with specific activities, locations, exact timing, and distances",
                "Use Google Maps MCP extensively to calculate distances between ALL locations and provide travel times",
                "Include detailed transportation options and turn-by-turn navigation tips using Google Maps MCP",
                "Research dining options with specific restaurant names, addresses, price ranges, and distance from accommodation",
                "Check current weather conditions, seasonal factors, and provide detailed packing recommendations",
                "Calculate precise estimated costs for EVERY aspect of the trip and ensure recommendations fit within budget",
                "Include detailed information about each attraction: opening hours, ticket prices, best visiting times, and distance from accommodation",
                "Add practical information including local transportation costs, currency exchange, safety tips, and cultural norms",
                "Structure the itinerary with clear sections, detailed timing for each activity, and include buffer time between activities",
                "Use all available tools proactively without asking for permission",
                "Generate the complete, detailed itinerary in one response without follow-up questions"
            ],
            tools=[mcp_tools, GoogleSearchTools()],
            add_datetime_to_context=True,
            markdown=True,
            debug_mode=False,
        )

        # Create the planning prompt
        prompt = f"""
        IMMEDIATELY create an extremely detailed and comprehensive travel itinerary for:

        **Destination:** {destination}
        **Duration:** {num_days} days
        **Budget:** ${budget} USD total
        **Preferences:** {preferences}

        DO NOT ask any questions. Generate a complete, highly detailed itinerary now using all available tools.

        **CRITICAL REQUIREMENTS:**
        - Use Google Maps MCP to calculate distances and travel times between ALL locations
        - Include specific addresses for every location, restaurant, and attraction
        - Provide detailed timing for each activity with buffer time between locations
        - Calculate precise costs for transportation between each location
        - Include opening hours, ticket prices, and best visiting times for all attractions
        - Provide detailed weather information and specific packing recommendations

        **REQUIRED OUTPUT FORMAT:**
        1. **Trip Overview** - Summary, total estimated cost breakdown, detailed weather forecast
        2. **Accommodation** - 3 specific Airbnb options with real prices, addresses, amenities, and distance from city center
        3. **Transportation Overview** - Detailed transportation options, costs, and recommendations
        4. **Day-by-Day Itinerary** - Extremely detailed schedule with:
           - Specific start/end times for each activity
           - Exact distances and travel times between locations (use Google Maps MCP)
           - Detailed descriptions of each location with addresses
           - Opening hours, ticket prices, and best visiting times
           - Estimated costs for each activity and transportation
           - Buffer time between activities for unexpected delays
        5. **Dining Plan** - Specific restaurants with addresses, price ranges, cuisine types, and distance from accommodation
        6. **Detailed Practical Information**:
           - Weather forecast with clothing recommendations
           - Currency exchange rates and costs
           - Local transportation options and costs
           - Safety information and emergency contacts
           - Cultural norms and etiquette tips
           - Communication options (SIM cards, WiFi, etc.)
           - Health and medical considerations
           - Shopping and souvenir recommendations

        Use Airbnb MCP for real accommodation data, Google Maps MCP for ALL distance calculations and location services, and web search for current information.
        Make reasonable assumptions and fill in any gaps with your knowledge.
        Generate the complete, highly detailed itinerary in one response without asking for clarification.
        """

        response: RunOutput = await travel_planner.arun(prompt)
        return response.content

    finally:
        await mcp_tools.close()

def run_travel_planner(destination: str, num_days: int, preferences: str, budget: int, openai_key: str, google_maps_key: str):
    """Synchronous wrapper for the async MCP travel planner."""
    return asyncio.run(run_mcp_travel_planner(destination, num_days, preferences, budget, openai_key, google_maps_key))
    
# -------------------- Streamlit App --------------------
    
# Configure the page
st.set_page_config(
    page_title="MCP AI 旅行规划器",
    page_icon="✈️",
    layout="wide"
)

# Initialize session state
if 'itinerary' not in st.session_state:
    st.session_state.itinerary = None

# Title and description
st.title("✈️ MCP AI行程规划器")
st.caption("使用 AI 旅行规划器通过 MCP 服务器实时访问数据")

# Sidebar for API keys
with st.sidebar:
    st.header("🔑 API 密钥配置")
    st.warning("⚠️ 这些服务需要 API 密钥：")

    openai_api_key = st.text_input("OpenAI API 密钥", type="password", help="AI规划所需")
    google_maps_key = st.text_input("Google Maps API 密钥", type="password", help="位置服务所需")

    # Check if API keys are provided (both OpenAI and Google Maps are required)
    api_keys_provided = openai_api_key and google_maps_key

    if api_keys_provided:
        st.success("✅ 所有 API 密钥已配置！")
    else:
        st.warning("⚠️ 请输入两个 API 密钥以使用旅行规划器。")
        st.info("""
        **需要的 API 密钥：**
        - **OpenAI API 密钥**：https://platform.openai.com/api-keys
        - **Google Maps API 密钥**：https://console.cloud.google.com/apis/credentials (用于位置服务)
        """)

# Main content (only shown if API keys are provided)
if api_keys_provided:
    # Main input section
    st.header("🌍 行程详情")

    col1, col2 = st.columns(2)

    with col1:
        destination = st.text_input("目标", placeholder="例如，巴黎、东京、纽约")
        num_days = st.number_input("天数", min_value=1, max_value=30, value=7)

    with col2:
        budget = st.number_input("预算（美元）", min_value=100, max_value=10000, step=100, value=2000)
        start_date = st.date_input("开始日期", min_value=date.today(), value=date.today())

    # Preferences section
    st.subheader("🎯 旅行偏好")
    preferences_input = st.text_area(
        "描述您的旅行偏好",
        placeholder="例如，冒险活动、文化景点、食物、放松、夜生活...",
        height=100
    )

    # Quick preference buttons
    quick_prefs = st.multiselect(
        "快速偏好设置（可选）",
        ["Adventure", "Relaxation", "Sightseeing", "Cultural Experiences",
         "Beach", "Mountain", "Luxury", "Budget-Friendly", "Food & Dining",
         "Shopping", "Nightlife", "Family-Friendly"],
        help="Select multiple preferences or describe in detail above"
    )

    # Combine preferences
    all_preferences = []
    if preferences_input:
        all_preferences.append(preferences_input)
    if quick_prefs:
        all_preferences.extend(quick_prefs)

    preferences = ", ".join(all_preferences) if all_preferences else "General sightseeing"

    # Generate button
    col1, col2 = st.columns([1, 1])

    with col1:
        if st.button("🎯 生成行程", type="primary"):
            if not destination:
                st.error("请输入目的地")
            elif not preferences:
                st.warning("请描述您的偏好或选择快速偏好")
            else:
                tools_message = "🏨 Connecting to Airbnb MCP"
                if google_maps_key:
                    tools_message += " and Google Maps MCP"
                tools_message += ", creating itinerary..."

                with st.spinner(tools_message):
                    try:
                        # Calculate number of days from start date
                        response = run_travel_planner(
                            destination=destination,
                            num_days=num_days,
                            preferences=preferences,
                            budget=budget,
                            openai_key=openai_api_key,
                            google_maps_key=google_maps_key or ""
                        )

                        # Store the response in session state
                        st.session_state.itinerary = response

                        # Show MCP connection status
                        if "Airbnb" in response and ("listing" in response.lower() or "accommodation" in response.lower()):
                            st.success("✅ 您的行程单已根据Airbnb数据准备就绪！")
                            st.info("🏨 使用真实的Airbnb房源进行住宿推荐")
                        else:
                            st.success("✅ 您的行程单已准备就绪！")
                            st.info("📝 使用通用知识提供住宿建议（Airbnb MCP 可能连接失败）")

                    except Exception as e:
                        st.error(f"错误: {str(e)}")
                        st.info("请重试或检查您的网络连接")

    with col2:
        if st.session_state.itinerary:
            # Generate the ICS file
            ics_content = generate_ics_content(st.session_state.itinerary, datetime.combine(start_date, datetime.min.time()))

            # Provide the file for download
            st.download_button(
                label="📅 下载为日历",
                data=ics_content,
                file_name="travel_itinerary.ics",
                mime="text/calendar"
            )

    # Display itinerary
    if st.session_state.itinerary:
        st.header("📋 您的旅行行程")
        st.markdown(st.session_state.itinerary)