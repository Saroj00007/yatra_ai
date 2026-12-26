from dataclasses import dataclass
from typing import Protocol


class TripRepository(Protocol):

    def get_trip_for_user(
        self,
        trip_id: str,
        user_id: str,
    ) -> dict | None:
        ...


@dataclass
class TravelContext:
    user_id: str
    trip_repository: TripRepository