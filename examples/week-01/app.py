from typing import Annotated

from fastapi import FastAPI
from pydantic import BaseModel, StringConstraints

app = FastAPI()


class IntentRequest(BaseModel):
    message: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class IntentResponse(BaseModel):
    category: str
    next_step: str
    needs_clarification: bool


@app.post("/api/intent", response_model=IntentResponse)
def detect_intent(_request: IntentRequest) -> IntentResponse:
    return IntentResponse(
        category="LOOKUP_TICKET",
        next_step="LOOKUP_OWN_TICKET",
        needs_clarification=False,
    )
