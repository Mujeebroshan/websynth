from typing import TypedDict

class JobState(TypedDict):
    status: str
    retries: int
    timestamps: dict
