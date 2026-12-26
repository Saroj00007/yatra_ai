import json
import logging

from pydantic import BaseModel, Field
from langchain.tools import tool, ToolRuntime

from yatra_ai.context import TravelContext


logger = logging.getLogger(__name__)


class SavedTripInput(BaseModel):
    trip_id: str = Field(
        min_length=1,
        max_length=64,
        description="The ID of the saved trip to retrieve.",
    )


@tool(args_schema=SavedTripInput)
def get_saved_trip(
    trip_id: str,
    runtime: ToolRuntime[TravelContext],
) -> str:
    """Retrieve a saved trip belonging to the authenticated user."""

    user_id = runtime.context.user_id
    repository = runtime.context.trip_repository

    try:
        trip = repository.get_trip_for_user(
            trip_id=trip_id,
            user_id=user_id,
        )

        if trip is None:
            return "The requested trip was not found."

        return json.dumps(trip, default=str)

    except Exception:
        logger.exception(
            "Failed to retrieve saved trip. user_id=%s",
            user_id,
        )

        return "Unable to retrieve the saved trip right now."