from typing import Literal

from state import InterviewState


def should_continue_from_greeting(
    state: InterviewState,
) -> Literal["ask_age", "greeting"]:
    return "ask_age" if state.get("valid", False) else "greeting"


def should_continue_from_age(
    state: InterviewState,
) -> Literal["ask_experience", "ask_age"]:
    return "ask_experience" if state.get("valid", False) else "ask_age"


def should_continue_from_experience(
    state: InterviewState,
) -> Literal["end_interview", "ask_experience"]:
    return "end_interview" if state.get("valid", False) else "ask_experience"
