from typing import TypedDict, NotRequired, Literal

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver


# 1. Define shared conversation state.
class TripState(TypedDict):
    user_request: NotRequired[str]
    destination: NotRequired[str]
    duration_days: NotRequired[int]

    missing_fields: NotRequired[list[str]]

    assistant_response: NotRequired[str]
    destination_info: NotRequired[str]
    itinerary: NotRequired[str]


# 2. Validate available information.
def validate_trip(state: TripState):

    missing = []

    if not state.get("destination"):
        missing.append("destination")

    duration = state.get("duration_days")

    if duration is None or duration < 1:
        missing.append("duration_days")

    return {
        "missing_fields": missing
    }


# 3. Choose the next node.
def route_after_validation(
    state: TripState,
) -> Literal["clarify", "retrieve"]:

    if state["missing_fields"]:
        return "clarify"

    return "retrieve"


# 4. Ask the user for missing information.
def ask_clarification(state: TripState):

    missing = state["missing_fields"]

    questions = {
        "destination": "Where would you like to travel?",
        "duration_days": "How many days will your trip last?",
    }

    question = " ".join(
        questions[field] for field in missing
    )

    return {
        "assistant_response": question
    }


# 5. Retrieve destination information.
def retrieve_destination_info(state: TripState):

    destination = state["destination"]

    return {
        "destination_info": (
            f"{destination} is a popular tourist destination "
            "with beautiful landscapes and attractions."
        )
    }


# 6. Generate itinerary.
def generate_itinerary(state: TripState):

    return {
        "itinerary": (
            f"Your {state['duration_days']}-day trip "
            f"to {state['destination']} is ready.\n"
            f"{state['destination_info']}"
        )
    }


# 7. Build the graph.
builder = StateGraph(TripState)

builder.add_node("validate", validate_trip)
builder.add_node("clarify", ask_clarification)
builder.add_node("retrieve", retrieve_destination_info)
builder.add_node("generate", generate_itinerary)

builder.add_edge(START, "validate")

builder.add_conditional_edges(
    "validate",
    route_after_validation,
    {
        "clarify": "clarify",
        "retrieve": "retrieve",
    },
)

builder.add_edge("clarify", END)
builder.add_edge("retrieve", "generate")
builder.add_edge("generate", END)


# 8. Configure checkpointing.
checkpointer = InMemorySaver()

trip_graph = builder.compile(
    checkpointer=checkpointer
)