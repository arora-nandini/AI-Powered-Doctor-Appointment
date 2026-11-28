import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def generate_response(query, context=None):
    try:
        # 🔥 SHORT + FAST PROMPTS

        if context:
            prompt = f"""
Answer in 3-4 short lines only.
Do not give examples or extra explanation.

Context: {context}

Q: {query}
A:
"""
        else:
            prompt = f"""
Answer briefly and clearly in 2-3 sentences.

Q: {query}
A:
"""

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": "phi",
                "prompt": prompt,
                "stream": False,
                "options":{
                    "temperature":0.5,
                    "num_predict":80,
                }
            }
        )

        data = response.json()
        return data.get("response", "No response")

    except Exception as e:
        return f"Error: {str(e)}"