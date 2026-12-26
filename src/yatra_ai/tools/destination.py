from langchain.tools import tool

from yatra_ai.schemas.tool_input import HotelSearchInput


DESTINATIONS = {
    "pokhara": {
        "description": "A city known for lakes and mountain views.",
        "attractions": ["Phewa Lake", "Sarangkot", "Devi's Fall"],
    },
    "chitwan": {
        "description": "A destination known for wildlife and jungle experiences.",
        "attractions": ["Chitwan National Park", "Tharu villages"],
    },
}


@tool
def get_destination_info(destination: str) -> str:
    """Get tourism information and popular attractions for a Nepal destination."""

    normalized_destination = destination.strip().lower()

    information = DESTINATIONS.get(normalized_destination)

    if information is None:
        return f"No destination information found for {destination}."

    attractions = ", ".join(information["attractions"])

    return (
        f"Destination: {destination}\n"
        f"Description: {information['description']}\n"
        f"Popular attractions: {attractions}"
    )