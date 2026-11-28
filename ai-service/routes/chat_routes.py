from flask import Blueprint, request, jsonify
from services.chat_service import handle_chat

chat_bp = Blueprint("chat", __name__)

@chat_bp.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True)

    # 🔍 Debug logs (check terminal)
    print("RAW DATA:", request.data)
    print("JSON DATA:", data)

    # fallback: try form-data or raw text
    if not data:
        query = request.form.get("query") or request.args.get("query")
    else:
        query = data.get("query")

    if not query:
        return jsonify({"error": "Query is required"}), 400

    response = handle_chat(query)

    return jsonify({"response": response})