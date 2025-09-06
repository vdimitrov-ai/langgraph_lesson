from langgraph.graph import END, StateGraph

from nodes import ask_age, ask_experience, end_interview, greeting
from state import InterviewState
from transition import (should_continue_from_age,
                        should_continue_from_experience,
                        should_continue_from_greeting)
from validate import validate_age, validate_experience, validate_name

workflow = StateGraph(InterviewState)

workflow.add_node("greeting", greeting)
workflow.add_node("validate_name", validate_name)
workflow.add_node("ask_age", ask_age)
workflow.add_node("ask_experience", ask_experience)
workflow.add_node("end_interview", end_interview)
workflow.add_node("validate_age", validate_age)
workflow.add_node("validate_experience", validate_experience)

workflow.set_entry_point("greeting")

workflow.add_edge("greeting", "validate_name")
workflow.add_conditional_edges(
    "validate_name",
    should_continue_from_greeting,
    {"ask_age": "ask_age", "greeting": "greeting"},
)

workflow.add_edge("ask_age", "validate_age")
workflow.add_conditional_edges(
    "validate_age",
    should_continue_from_age,
    {"ask_experience": "ask_experience", "ask_age": "ask_age"},
)

workflow.add_edge("ask_experience", "validate_experience")
workflow.add_conditional_edges(
    "validate_experience",
    should_continue_from_experience,
    {"end_interview": "end_interview", "ask_experience": "ask_experience"},
)

workflow.add_edge("end_interview", END)

app = workflow.compile()

if __name__ == "__main__":
    print("===Интервью с LangGraph ===")
    final_state = app.invoke({})
    print("\n=== Интервью завершено ===")
