from google import genai

client = genai.Client(api_key="AIzaSyDbBQPQ0WswK6ba7bo4TDyt7-pZHGqilNw")

def generate_answer(context, question):
    prompt = f"""
You are a helpful AI assistant.

Use only the context below.

Context:
{context}

Question:
{question}

Answer clearly and simply.
"""

    response = client.models.generate_content(
        model="gemini-pro",
        contents=prompt
    )

    return response.text