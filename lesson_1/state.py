from typing import TypedDict


class InterviewState(TypedDict):
    current_question: str
    stage: str
    messages: list
    retry_count: int
    name: str
    age: str
    experience: str
    valid: bool
    last_answer: str
