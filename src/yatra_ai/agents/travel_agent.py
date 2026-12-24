from langchain.agents import create_agent

from yatra_ai.tools.destination import get_destination_info

from langgraph.checkpoint.memory import InMemorySaver


SYSTEM_PROMPT = """
You are YatraAI, an AI-powered Nepal tourism assistant.

Your responsibility is to help users understand Nepal
and plan practical travel experiences.

Instructions:

1. Use get_destination_info when you need destination
   information from the available destination dataset.

2. Never invent information returned by tools.

3. If a tool cannot find the requested destination,
   communicate that limitation honestly.

4. Do not invent real-time prices or availability.

5. Explain your recommendations clearly and naturally.
"""


def create_travel_agent(model):

    checkpointer = InMemorySaver()

    agent = create_agent(
        model=model,
        tools=[get_destination_info],
        system_prompt=SYSTEM_PROMPT,
        checkpointer=checkpointer,
    )

    return agent