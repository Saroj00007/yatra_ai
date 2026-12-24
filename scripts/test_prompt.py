from yatra_ai.prompts.travel import TRAVEL_PROMPT

prompt_value = TRAVEL_PROMPT.invoke(
    {
        "destination": "Pokhara",
        "budget": 20000,
        "interests": "nature, hiking, and photography",
    }
)

messages = prompt_value.to_messages()

for message in messages:
    print(f"\nROLE: {message.type}")
    print(f"CONTENT: {message.content}")