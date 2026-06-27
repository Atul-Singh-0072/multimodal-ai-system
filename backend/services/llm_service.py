from openai import OpenAI
from dotenv import load_dotenv
import os
import base64

# LOAD ENV

load_dotenv()

# OpenRouter model IDs look like "provider/model". If the .env value
# isn't in that format (e.g. a leftover Groq id), fall back to a safe default.
def _pick(env_key, default):
    val = os.getenv(env_key, "")
    return val if "/" in val else default

# Vision-capable model (cheap + reliable). Override via .env MODEL_VISION.
# Free alternative: "meta-llama/llama-3.2-11b-vision-instruct:free"
VISION_MODEL = _pick("MODEL_VISION", "openai/gpt-4o-mini")

# OPENROUTER CLIENT

client = OpenAI(

    base_url="https://openrouter.ai/api/v1",

    api_key=os.getenv("OPENROUTER_API_KEY")

)

CHAT_MODEL = _pick("MODEL_NAME", "openai/gpt-3.5-turbo")

SYSTEM_PROMPT = """You are a helpful AI assistant.
Give clear, well-structured answers.
Use markdown (bold, bullet lists, code blocks) when it helps readability."""


def _messages(prompt):
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": prompt}
    ]


# CHAT FUNCTION (non-streaming)

def ask_llm(prompt):

    completion = client.chat.completions.create(
        model=CHAT_MODEL,
        messages=_messages(prompt),
        max_tokens=600
    )

    return completion.choices[0].message.content


# CHAT FUNCTION (streaming) -> yields text chunks

def ask_llm_stream(prompt):

    stream = client.chat.completions.create(
        model=CHAT_MODEL,
        messages=_messages(prompt),
        max_tokens=600,
        stream=True
    )

    for chunk in stream:
        delta = chunk.choices[0].delta.content
        if delta:
            yield delta


# VISION FUNCTION (real image understanding)

def ask_vision(prompt, image_path):

    with open(image_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()

    ext = image_path.rsplit(".", 1)[-1].lower()
    mime = {
        "png": "image/png",
        "webp": "image/webp",
        "gif": "image/gif"
    }.get(ext, "image/jpeg")

    completion = client.chat.completions.create(
        model=VISION_MODEL,
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:{mime};base64,{b64}"}
                    }
                ]
            }
        ],
        max_tokens=600
    )

    return completion.choices[0].message.content