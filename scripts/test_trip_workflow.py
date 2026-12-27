import asyncio
from pprint import pprint

from yatra_ai.workflows.trip_workflow import trip_workflow


async def main():

    print("\n--- TEST 1: Complete information ---")

    complete_result = await trip_workflow.ainvoke({
        "user_request": "Plan a 3-day trip to Pokhara.",
        "destination": "Pokhara",
        "duration_days": 3,
    })

    pprint(complete_result)

    print("\n--- TEST 2: Missing information ---")

    incomplete_result = await trip_workflow.ainvoke({
        "user_request": "Plan a trip for me.",
        "destination": "Pokhara",
    })

    pprint(incomplete_result)


if __name__ == "__main__":
    asyncio.run(main())