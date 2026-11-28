import requests
from utils.text_chunker import chunk_text
from utils.vector_store import VectorStore
from utils.llm import generate_response

# ==============================
# 🔹 DOCUMENT (RAG DATA)
# ==============================

DOCUMENT = """
Fever is a temporary increase in body temperature. It is often due to an illness.
You should drink plenty of fluids and get rest. Avoid oily and spicy foods.
Consult a doctor if fever persists for more than two days.
"""

CHUNKS = chunk_text(DOCUMENT)

vector_store = VectorStore()
vector_store.build_index(CHUNKS)
# convert chunk into embeding and stor
# ==============================
# 🔹 NODE BACKEND
# ==============================

NODE_BACKEND_URL = "http://localhost:5000/api"

# ==============================
# 🔹 MAIN FUNCTION
# ==============================

def handle_chat(query, user_id=None):
    query_lower = query.lower()

    if is_system_query(query_lower):
        return handle_system_query(query_lower, user_id)

    elif is_rag_query(query_lower):
        return handle_rag_query(query_lower)

    else:
        return handle_general_query(query_lower)


# ==============================
# 🔹 INTENT DETECTION
# ==============================

def is_system_query(query):
    keywords = [
        "doctor", "available", "availability",
        "appointment", "queue", "booking", "position"
    ]
    return any(word in query for word in keywords)


def is_rag_query(query):
    keywords = ["fever", "diet", "food", "health", "symptom"]
    return any(word in query for word in keywords)


# ==============================
# 🔹 SYSTEM HANDLER (NODE API)
# ==============================

def handle_system_query(query, user_id):
    try:
        # 🔹 QUEUE POSITION
        if "queue" in query or "position" in query:
            res = requests.get(
                f"{NODE_BACKEND_URL}/queue",
                params={"userId": user_id}
            )
            data = res.json()

            position = data.get("position")

            if position:
                return f"Your current queue position is {position}."
            else:
                return "You are not currently in any queue."

        # 🔹 DOCTOR AVAILABILITY
        elif "doctor" in query or "available" in query:
            res = requests.get(f"{NODE_BACKEND_URL}/doctors")
            doctors = res.json()

            # DEBUG (remove later if you want)
            print("DOCTORS RESPONSE:", doctors)

            if not doctors or isinstance(doctors, dict):
                return "No doctors are available right now."

            names = []

            for doc in doctors[:3]:
                name = "Doctor"
                user = doc.get("user")

                # ✅ Case 1: Proper populated user
                if isinstance(user, dict):
                    name = user.get("name", "Doctor")

                # ❌ Case 2: Not populated → fallback
                elif isinstance(user, str):
                    name = "Doctor"

                names.append(name)

            return f"Available doctors: {', '.join(names)}."

        # 🔹 APPOINTMENTS
        elif "appointment" in query:
            return "You can view or book appointments from your dashboard."

        else:
            return "System query detected, but not fully implemented."

    except Exception as e:
        return f"Error fetching system data: {str(e)}"


# ==============================
# 🔹 RAG HANDLER
# ==============================

def handle_rag_query(query):
    results = vector_store.search(query, k=1)
    context = " ".join(results)

    prompt = f"""
Answer in maximum 3-4 lines.

Context: {context}

Question: {query}

Answer:
"""
    return generate_response(prompt)


# ==============================
# 🔹 GENERAL LLM
# ==============================

def handle_general_query(query):
    prompt = f"""
Answer in 3-4 short lines only.

Question: {query}

Answer:
"""
    return generate_response(prompt)