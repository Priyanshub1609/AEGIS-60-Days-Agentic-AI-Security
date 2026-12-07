from typing import Literal, Optional
from pydantic import BaseModel, Field

class AEGISDecision(BaseModel):
    intent:str = Field(
        description="The user's primary initent"
    )

    city: Optional[str] = Field(
        default=None,
        description="City name if the request involves weather"
    )

    priority: Literal["low","medium","high"] = Field(
        description="Priority of the user's request"
    )

    requires_approval: bool = Field(
        description="Whether the proposed action needs human approval"
    )

    response: str = Field(
        description="A short explaination of the understood request"
    )