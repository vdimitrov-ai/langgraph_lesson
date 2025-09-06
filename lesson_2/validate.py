from langchain_core.messages import SystemMessage, HumanMessage

from config import SYSTEM_PROMPT
from state import InterviewState
from llm_tools import llm


def validate_name(state: InterviewState) -> InterviewState:
    answer = state.get("last_answer", "")
    prompt = f"Ответ: {answer} на вопрос {state['current_question']}. Верни только имя пользователя если оно корректное, иначе верни 'no'."
    messages = [SystemMessage(content=SYSTEM_PROMPT), HumanMessage(content=prompt)]
    result = llm.invoke(messages).content.strip().lower()
    if result != "no":
        state["name"] = result.capitalize()
        state["valid"] = True
        print(f"Отлично, {result.capitalize()}!")
    else:
        state["valid"] = False
        print("Пожалуйста, введите корректное имя")

    return state


def validate_age(state: InterviewState) -> InterviewState:
    answer = state.get("last_answer", "")
    prompt = f"Ответ: {answer} на вопрос {state['current_question']}. Верни только возраст пользователя если он корректный, иначе верни 'no'."
    messages = [SystemMessage(content=SYSTEM_PROMPT), HumanMessage(content=prompt)]
    result = llm.invoke(messages).content.strip().lower()
    if result != "no":
        age = int(answer.strip())
        if 16 <= age <= 80:
            state["age"] = str(result)
            state["valid"] = True
            print(f"Понятно, вам {age} лет.")
        else:
            state["valid"] = False
            print("Пожалуйста, введите корректный возраст (от 16 до 80 лет)")
    else:
        state["valid"] = False
        print("Пожалуйста, введите возраст числом")

    return state


def validate_experience(state: InterviewState) -> InterviewState:
    answer = state.get("last_answer", "")

    prompt = f"Ответ: {answer} на вопрос {state['current_question']}. Верни только опыт пользователя если он корректный, если о опыте не говорится, то верни 'no'."
    messages = [SystemMessage(content=SYSTEM_PROMPT), HumanMessage(content=prompt)]
    result = llm.invoke(messages).content.strip().lower()
    if result != "no":
        state["experience"] = result.strip()
        state["valid"] = True
        print("Спасибо за информацию об опыте!")
    else:
        state["valid"] = False
        print("Пожалуйста, расскажите подробнее")

    return state
