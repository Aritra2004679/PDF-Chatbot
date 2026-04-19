from groq import Groq
import os
from dotenv import load_dotenv

# Load .env variables
load_dotenv("API.env")

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_answer(query, context):
    prompt = f"""
You are a helpful AI assistant.

Use the context below to answer the question clearly and concisely.
If the answer is partially available, explain it properly.
If not present, say "I don't know".

Context:
{context}

Question:
{query}

Answer:
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=300
        )

        answer = response.choices[0].message.content.strip()

        if not answer:
            return "⚠️ No response generated. Try rephrasing."

        return answer

    except Exception as e:
        return f"❌ Error: {str(e)}"