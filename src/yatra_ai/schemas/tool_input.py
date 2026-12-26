from pydantic import BaseModel, Field


class HotelSearchInput(BaseModel):
    destination: str = Field(
        min_length=2,
        max_length=100,
        description="The destination where the user wants a hotel.",
    )

    max_price: int = Field(
        gt=0,
        description="Maximum hotel price per night in NPR.",
    )

    guests: int = Field(
        ge=1,
        le=20,
        description="Number of guests.",
    )