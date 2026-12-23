from pydantic import BaseModel, Field


class DayPlan(BaseModel):
    day: int = Field(description="Day number, starting from 1")
    title: str = Field(description="Short title for this day's plan")
    activities: list[str] = Field(
        description="Activities planned for this day"
    )


class TripItinerary(BaseModel):
    destination: str = Field(
        description="Main travel destination"
    )
    duration_days: int = Field(
        description="Total number of days in the trip"
    )
    estimated_total_budget_npr: float = Field(
        description="Estimated total trip budget in Nepalese rupees"
    )
    days: list[DayPlan] = Field(
        description="Daily itinerary in chronological order"
    )
    assumptions: list[str] = Field(
        description="Assumptions made while creating this itinerary"
    )