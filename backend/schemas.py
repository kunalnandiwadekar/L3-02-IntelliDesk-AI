from typing import Literal
from pydantic import BaseModel, Field


class TaskRequest(BaseModel):

    task_type: Literal[
        "email",
        "summary",
        "actions"
    ]

    user_input: str = Field(
        min_length=3,
        max_length=20000
    )

    tone: Literal[
        "Professional",
        "Concise",
        "Friendly"
    ] = "Professional"


class TaskResponse(BaseModel):

    id: int
    task_type: str
    output: str