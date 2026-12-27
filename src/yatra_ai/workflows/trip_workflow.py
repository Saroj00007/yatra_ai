from typing import TypedDict, NotRequired, Literal

from langgraph.graph import StateGraph, START, END


# 1. Define graph state.
class TripState(TypedDict):
    user_request: str

    destination: NotRequired[str | None]
    duration_days: NotRequired[int | None]

    missing_fields: NotRequired[list[str]]

    destination_info: NotRequired[str]
    itinerary: NotRequired[str]
    clarification_question: NotRequired[str]


# 2. Validate the supplied trip details.
def validate_trip_details(state: TripState):

    missing_fields = []

    if not state.get("destination"):
        missing_fields.append("destination")

    duration = state.get("duration_days")

    if duration is None or duration < 1:
        missing_fields.append("duration_days")

    return {
        "missing_fields": missing_fields
    }


# 3. Decide the next node.
def route_after_validation(
    state: TripState,
) -> Literal["clarify", "retrieve"]:

    if state["missing_fields"]:
        return "clarify"

    return "retrieve"


# 4. Ask for missing information.
def ask_clarification(state: TripState):

    missing = state["missing_fields"]

    return {
        "clarification_question": (
            f"I need some more information: {', '.join(missing)}."
        )
    }


# 5. Retrieve destination information.
def retrieve_destination_info(state: TripState):

    destination = state["destination"]

    destination_info = (
        f"{destination} is a popular tourist destination "
        "known for its lakes and mountain views."
    )

    return {
        "destination_info": destination_info
    }


# 6. Generate itinerary.
def generate_itinerary(state: TripState):

    destination = state["destination"]
    duration = state["duration_days"]

    itinerary = (
        f"{duration}-day trip to {destination}.\n"
        f"Information: {state['destination_info']}"
    )

    return {
        "itinerary": itinerary
    }


# 7. Build graph.
builder = StateGraph(TripState)

builder.add_node("validate", validate_trip_details)
builder.add_node("clarify", ask_clarification)
builder.add_node("retrieve", retrieve_destination_info)
builder.add_node("generate", generate_itinerary)


# 8. Connect graph.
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


# 9. Compile.
trip_workflow = builder.compile()