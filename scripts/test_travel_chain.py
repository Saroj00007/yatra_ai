import asyncio

from dotenv import load_dotenv

from yatra_ai.chains.travel_chain import create_travel_chain


async def main():
    load_dotenv()

    travel_chain = await create_travel_chain()

    result = await travel_chain.ainvoke(
        {
            "destination": "Pokhara",
            "budget": 20000,
            "interests": "nature, hiking, and photography",
        }
    )

    print("\nYATRAAI RESPONSE\n")
    print(result)


if __name__ == "__main__":
    asyncio.run(main())