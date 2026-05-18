from groq import Groq
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_answer(query, context, chat_history):

    messages = [
        {
            "role": "system",
            "content": (
                "You are an intelligent PDF assistant. "
                "Answer ONLY from the provided PDF context. "
                "If the answer is not available in the PDF, say "
                "'I could not find this in the uploaded PDF.'"
            )
        }
    ]

    # Add previous conversation history properly
    for role, message in chat_history:

        if role == "user":
            messages.append({
                "role": "user",
                "content": message
            })

        elif role == "assistant":
            messages.append({
                "role": "assistant",
                "content": message
            })

    # Current query + retrieved context
    prompt = f"""
Context:
{context}

Question:
{query}

Answer conversationally and clearly.
"""

    messages.append({
        "role": "user",
        "content": prompt
    })

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=messages,
            temperature=0.3,
            max_tokens=500
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"