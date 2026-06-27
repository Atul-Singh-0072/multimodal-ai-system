from services.llm_service import ask_vision


def image_chat(image_path, question):

    prompt = question.strip() if question else "Describe this image in detail."

    try:
        return ask_vision(prompt, image_path)
    except Exception as e:
        return f"⚠️ Vision error: {e}. (Set a vision model in backend/.env: MODEL_VISION)"
