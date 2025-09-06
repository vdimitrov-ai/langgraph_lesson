from state import InterviewState


def greeting(state: InterviewState) -> InterviewState:
    question = "Добро пожаловать! Как вас зовут?"
    print(question)
    answer = input("Ваш ответ: ")

    return {
        **state,
        "current_question": question,
        "stage": "greeting",
        "messages": [{"role": "assistant", "content": question}],
        "last_answer": answer,
        "retry_count": 0,
    }


def ask_age(state: InterviewState) -> InterviewState:
    question = f"Приятно познакомиться, {state.get('name', '')}! Сколько вам лет?"
    print(question)
    answer = input("Ваш ответ: ")

    return {
        **state,
        "current_question": question,
        "stage": "ask_age",
        "messages": state.get("messages", [])
        + [{"role": "assistant", "content": question}],
        "last_answer": answer,
        "retry_count": 0,
    }


def ask_experience(state: InterviewState) -> InterviewState:
    question = "Расскажите кратко о вашем опыте работы:"
    print(question)
    answer = input("Ваш ответ: ")

    return {
        **state,
        "current_question": question,
        "stage": "ask_experience",
        "messages": state.get("messages", [])
        + [{"role": "assistant", "content": question}],
        "last_answer": answer,
        "retry_count": 0,
    }


def end_interview(state: InterviewState) -> InterviewState:
    summary = f"""
Спасибо за интервью!
Краткая информация:
- Имя: {state.get('name', 'Не указано')}
- Возраст: {state.get('age', 'Не указан')} лет
- Опыт: {state.get('experience', 'Не указан')[:50]}...

До свидания!
"""
    print(summary)
    return {
        **state,
        "current_question": summary,
        "stage": "end_interview",
        "messages": state.get("messages", [])
        + [{"role": "assistant", "content": summary}],
    }
