from state import InterviewState


def validate_name(state: InterviewState) -> InterviewState:
    answer = state.get("last_answer", "")
    if len(answer.strip()) >= 2 and answer.strip().isalpha():
        state["name"] = answer.strip()
        state["valid"] = True
        print(f"Отлично, {answer}!")
    else:
        state["valid"] = False
        print("Пожалуйста, введите корректное имя (минимум 2 буквы)")

    return state


def validate_age(state: InterviewState) -> InterviewState:
    answer = state.get("last_answer", "")
    try:
        age = int(answer.strip())
        if 16 <= age <= 80:
            state["age"] = str(age)
            state["valid"] = True
            print(f"Понятно, вам {age} лет.")
        else:
            state["valid"] = False
            print("Пожалуйста, введите корректный возраст (от 16 до 80 лет)")
    except ValueError:
        state["valid"] = False
        print("Пожалуйста, введите возраст числом")

    return state


def validate_experience(state: InterviewState) -> InterviewState:
    answer = state.get("last_answer", "")
    if len(answer.strip()) >= 10:
        state["experience"] = answer.strip()
        state["valid"] = True
        print("Спасибо за информацию об опыте!")
    else:
        state["valid"] = False
        print("Пожалуйста, расскажите подробнее (минимум 10 символов)")

    return state
