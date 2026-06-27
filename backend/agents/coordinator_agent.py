from agents.chat_agent import chat_with_ai
from agents.rag_agent import rag_chat, ask_pdf
from agents.vision_agent import image_chat

def coordinator(task_type, data):

    if task_type == "chat":
        return chat_with_ai(data)

    elif task_type == "pdf":
        return rag_chat(data)

    elif task_type == "pdf-question":
        return ask_pdf(data)

    elif task_type == "image":

        return image_chat(
            data["filepath"],
            data["question"]
        )

    return "Unknown task"