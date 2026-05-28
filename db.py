import psycopg2

# PostgreSQL Connection
conn = psycopg2.connect(
    host="localhost",
    database="Chatbot_memory_db",
    user="postgres",
    password="database@1439",
    port="5432"
)
cursor = conn.cursor()
print("Database connected successfully!")

# Save Chat
def save_chat(session_id,user_message,bot_response,chat_title,pdf_name):
    cursor.execute(
        """
        INSERT INTO chat_memory
        (session_id,user_message,bot_response,chat_title,pdf_name)
        VALUES (%s, %s, %s, %s, %s)
        """,
        (
            session_id,user_message,bot_response,chat_title,pdf_name)
    )
    conn.commit()

# Load Chat History
def load_chat_history(session_id):
    query = """
    SELECT user_message, bot_response
    FROM chat_memory
    WHERE session_id = %s
    ORDER BY created_at ASC
    """
    cursor.execute(query, (session_id,))
    return cursor.fetchall()

# Load All Conversations
def load_all_sessions():

    query = """
    SELECT session_id, MIN(chat_title)
    FROM chat_memory
    GROUP BY session_id
    ORDER BY session_id DESC
    """

    cursor.execute(query)

    return cursor.fetchall()

# Delete One Chat Session
def delete_chat_session(session_id):
    query = """
    DELETE FROM chat_memory
    WHERE session_id = %s
    """
    cursor.execute(query, (session_id,))
    conn.commit()

# Delete All Chats
def delete_all_chats():
    query = """
    DELETE FROM chat_memory
    """
    cursor.execute(query)
    conn.commit()
