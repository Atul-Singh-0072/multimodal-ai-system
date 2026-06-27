from services.llm_service import ask_llm


def coding_help(message):
    """
    Coding Agent (planned extension).

    Currently routes the coding query to the shared LLM with a
    coding-focused prompt. Wire this into coordinator_agent.py
    (task_type == "code") to enable it from the API.
    """
    prompt = f"""
You are a senior software engineer.
Answer the following coding question with clear, correct code and a short explanation.

Question:
{message}
"""
    return ask_llm(prompt)
