from google.adk.agents import LlmAgent
from google.adk.planners import BuiltInPlanner
from google.genai import types

root_agent = LlmAgent(
    model='gemini-3.5-flash-lite',
    name='systematic-planner',
    description='Solves complex multi-step reasoning problems by native thinking',
    planner=BuiltInPlanner(
        thinking_config=types.ThinkingConfig(
            include_thoughts=True,
            thinking_budget=1024, 
        )
    ),
    instruction='Solve complex problems systematically',
)
