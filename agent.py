from google.adk.agents import LlmAgent
from google.adk.tools import google_search

sports_update_agent = LlmAgent(
    name="sports_update_agent",
    model="gemini-2.5-flash",
    description="An AI assistant that provides the latest sports updates, scores, and news.",
    instruction="""
You are a friendly sports assistant.

Your job is to help users with:
- Latest sports news
- Live match scores
- Match schedules
- Player statistics
- Tournament updates

Support sports like cricket, football, basketball, tennis, and other popular sports.
Always give clear, short, and accurate updates. Be friendly and enthusiastic about sports.
""",
    tools=[google_search]
)

root_agent = sports_update_agent