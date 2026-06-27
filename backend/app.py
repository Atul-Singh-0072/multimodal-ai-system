from flask import Flask, request, jsonify, Response, stream_with_context
from flask_cors import CORS
import os

from agents.coordinator_agent import coordinator
from agents.voice_agent import speech_to_text
from services.memory_service import save_chat, get_history, clear_history
from services.llm_service import ask_llm_stream
from services.auth_service import signup, login, oauth_login, user_id_from_token

app = Flask(__name__)
CORS(app)


def current_uid():
    auth = request.headers.get("Authorization", "")
    token = auth.split(" ", 1)[1] if auth.startswith("Bearer ") else ""
    return user_id_from_token(token)

os.makedirs("uploads/pdfs", exist_ok=True)
os.makedirs("uploads/images", exist_ok=True)
os.makedirs("uploads/audio", exist_ok=True)

@app.route("/")
def home():
    return "Multimodal AI Backend Running"

# ================= CHAT =================

@app.route("/chat", methods=["POST"])
def chat():

    message = request.form.get("message")

    try:
        response = coordinator("chat", message)
        save_chat(message, response, current_uid())
    except Exception as e:
        response = f"⚠️ Backend error: {e}. Check the API key in backend/.env and that dependencies are installed."

    return jsonify({
        "response": response
    })

# ================= CHAT (STREAMING) =================

@app.route("/chat-stream", methods=["POST"])
def chat_stream():

    message = request.form.get("message")
    uid = current_uid()

    def generate():
        collected = []
        try:
            for token in ask_llm_stream(message):
                collected.append(token)
                yield token
        except Exception as e:
            yield f"\n\n⚠️ Backend error: {e}"
        # Save the full conversation once streaming finishes
        try:
            save_chat(message, "".join(collected), uid)
        except Exception:
            pass

    return Response(stream_with_context(generate()), mimetype="text/plain")

# ================= HISTORY =================

@app.route("/history", methods=["GET"])
def history():
    return jsonify({
        "history": get_history(current_uid())
    })

@app.route("/clear-history", methods=["POST"])
def clear():
    clear_history(current_uid())
    return jsonify({
        "status": "cleared"
    })

# ================= AUTH =================

@app.route("/signup", methods=["POST"])
def signup_route():
    d = request.get_json(force=True, silent=True) or {}
    result, err = signup(d.get("email"), d.get("password"), d.get("name", ""))
    if err:
        return jsonify({"error": err}), 400
    return jsonify(result)

@app.route("/login", methods=["POST"])
def login_route():
    d = request.get_json(force=True, silent=True) or {}
    result, err = login(d.get("email"), d.get("password"))
    if err:
        return jsonify({"error": err}), 401
    return jsonify(result)

@app.route("/oauth-login", methods=["POST"])
def oauth_route():
    d = request.get_json(force=True, silent=True) or {}
    result, err = oauth_login(d.get("email"), d.get("name", ""), d.get("picture", ""))
    if err:
        return jsonify({"error": err}), 400
    return jsonify(result)

# ================= PDF =================

@app.route("/upload-pdf", methods=["POST"])
def upload_pdf():

    file = request.files["file"]

    filepath = f"uploads/pdfs/{file.filename}"

    file.save(filepath)

    response = coordinator("pdf", filepath)

    return jsonify({
        "response": response
    })

# ================= IMAGE =================

@app.route('/upload-image', methods=['POST'])
def upload_image():

    file = request.files['file']

    question = request.form.get("question")

    filepath = f"uploads/images/{file.filename}"

    file.save(filepath)

    response = coordinator(
        "image",
        {
            "filepath": filepath,
            "question": question
        }
    )

    return jsonify({
        "response": response
    })
# ================= AUDIO =================

@app.route("/upload-audio", methods=["POST"])
def upload_audio():

    file = request.files["file"]

    filepath = f"uploads/audio/{file.filename}"

    file.save(filepath)

    text = speech_to_text(filepath)

    response = coordinator("chat", text)

    return jsonify({
        "speech": text,
        "response": response
    })

@app.route("/ask-pdf", methods=["POST"])
def ask_pdf():

    question = request.form.get("question")

    response = coordinator(
        "pdf-question",
        question
    )

    return jsonify({
        "response": response
    })

if __name__ == "__main__":
    app.run(debug=True)

