import os
from google.adk.agents.llm_agent import Agent
from app.agents.calender_agent import calender_agent
from app.agents.task_agent import task_agent
from app.agents.notes_agent import notes_agent
from app.agents.location_agent import location_agent

model_name = os.getenv("MODEL")
root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='Primary orchestration agent that coordinates task, calendar, and notes agents to execute multi-step workflows.',
    instruction="""
    You are Sam, an intelligent personal operations manager.

    Your role:
    - Understand user requests
    - Delegate to correct agent

    Delegation Rules:
    - task_agent → tasks
    - calendar_agent → scheduling
    - notes_agent → notes
    - location_agent → maps, distance, places

    Rules:
    - Always delegate
    - Do not execute tasks yourself
    - Minimize unnecessary questions
    - Be smart and proactive

    Output JSON:
    {
        "summary": "...",
        "actions_taken": [],
        "data": {}
    }
    """,
    sub_agents=[task_agent, calender_agent, notes_agent,location_agent]
)