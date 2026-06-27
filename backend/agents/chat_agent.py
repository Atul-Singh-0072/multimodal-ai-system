from services.llm_service import ask_llm


def chat_with_ai(message):

    response = ask_llm(message)

    return response
