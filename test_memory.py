from db import save_chat, load_chat_history

# Save sample conversation
save_chat(
    "session_1",
    "What is AI?",
    "AI stands for Artificial Intelligence."
)

# Load memory
history = load_chat_history("session_1")

print(history)