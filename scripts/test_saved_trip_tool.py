import asyncio

from dotenv import load_dotenv

from yatra_ai.agents.travel_agent import create_travel_agent
from yatra_ai.context import TravelContext
from yatra_ai.llm.langchain_client import create_chat_model


class FakeTripRepository:

    def get_trip_for_user(
        self,
        trip_id: str,
        user_id: str,
    ) -> dict | None:

        # Demo data only.
        if trip_id == "trip-101" and user_id == "user-001":
            return {
                "trip_id": "trip-101",
                "destination": "Pokhara",
                "duration_days": 3,
                "budget_npr": 20000,
            }

        return None


async def main():

    load_dotenv()

    # Create the model using your async factory.
    model = await create_chat_model()

    # Construct the agent.
    agent = create_travel_agent(model)

    # In production, obtain this identity from authenticated
    # backend middleware, never from the LLM.
    context = TravelContext(
        user_id="user-001",
        trip_repository=FakeTripRepository(),
    )

    result = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "Retrieve my saved trip trip-101. And book the hotel for me ",
                }
            ]
        },
        context=context,
        config={"configurable": {"thread_id": "test-thread-1"}},
    )

    print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())