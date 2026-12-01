import datetime as dt

from pydantic import Field

from snow_today_webapp_ingest.types_.base import BaseModel

class HistoricDates(BaseModel):
    """A list of valid dates for historic cog data for a region."""

    dates: list[dt.date] = Field(
        description="The list of dates for which there is historic cog"
                    "data for this region",
    )
