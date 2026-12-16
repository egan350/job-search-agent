from pydantic import BaseModel, Field


class SearchPlan(BaseModel):

    position: str

    location: str

    keywords: list[str] = Field(default_factory=list)

    remote_preference: str

    search_queries: list[str] = Field(
        min_length=1,
        max_length=10
    )
