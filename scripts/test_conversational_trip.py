import asyncio
from pprint import pprint

from yatra_ai.workflows.conversational_trip import trip_graph


async def main():

    # One ID represents one conversation.
    config = {
        "configurable": {
            "thread_id": "trip-session-001"
        }
    }

    # TURN 1: User provides destination only.
    print("\n--- TURN 1 ---")

    first_result = await trip_graph.ainvoke(
        {
            "user_request": "I want to visit Pokhara.",
            "destination": "Pokhara",
        },
        config=config,
    )

    print("YatraAI:")
    print(first_result["assistant_response"])

    # TURN 2: User provides the missing duration.
    print("\n--- TURN 2 ---")

    second_result = await trip_graph.ainvoke(
        {
            "user_request": "Three days.",
            "duration_days": 3,
        },
        config=config,
    )

    print("YatraAI:")
    print(second_result["itinerary"])

    print("\n--- FINAL STATE ---")
    pprint(second_result)


if __name__ == "__main__":
    asyncio.run(main())