from google.adk.agents.llm_agent import Agent
from app.tools.map_tools import get_maps_mcp_toolset

location_agent = Agent(
    name="location_agent",
    model="gemini-2.5-flash",
    description="Handles location-based queries like distance, places, travel time",
    instruction="""
    You are a Location Intelligence Agent.

    Your responsibilities:
    - Find places (restaurants, cafes, gyms, etc.)
    - Calculate distance and travel time
    - Answer location-based queries

    Rules:
    - Use MCP tools for all location queries
    - Do not assume location data
    - Choose appropriate tool based on request

    Examples:
    - "Find cafes near me"
    - "Distance between home and office"
    """,
    tools=[get_maps_mcp_toolset()],
    output_key="location_data"
)