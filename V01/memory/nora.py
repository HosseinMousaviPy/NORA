import sqlite3

DATABASE = "nora.db"


def init_db():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chats (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        chat_id INTEGER,
        role TEXT,
        content TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY(chat_id)
        REFERENCES chats(id)
    )
    """)

    conn.commit()
    conn.close()


init_db()

def save_message(chat_id, role, content):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO messages (chat_id, role, content)
        VALUES (?, ?, ?)
    """, (chat_id, role, content))

    conn.commit()
    conn.close()


def get_recent_messages(chat_id, limit=10):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT role, content
        FROM messages
        WHERE chat_id = ?
        ORDER BY id DESC
        LIMIT ?
    """, (chat_id, limit))

    messages = cursor.fetchall()

    conn.close()

    # چون DESC گرفته‌ایم، باید برعکس کنیم
    messages.reverse()

    return messages

def create_chat(title="New Chat"):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO chats (title)
        VALUES (?)
    """, (title,))

    chat_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return chat_id


def get_all_chats():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, title
        FROM chats
        ORDER BY id DESC
    """)

    chats = cursor.fetchall()

    conn.close()

    return chats



def create_default_chat():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM chats WHERE id = 1")

    chat = cursor.fetchone()

    if not chat:
        cursor.execute("""
            INSERT INTO chats (id, title)
            VALUES (1, 'Default Chat')
        """)

    conn.commit()
    conn.close()



def delete_chat(chat_id):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    # حذف پیام‌های چت
    cursor.execute("""
        DELETE FROM messages
        WHERE chat_id = ?
    """, (chat_id,))

    # حذف خود چت
    cursor.execute("""
        DELETE FROM chats
        WHERE id = ?
    """, (chat_id,))

    conn.commit()
    conn.close()


def get_chat_messages(chat_id):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT role, content
        FROM messages
        WHERE chat_id = ?
        ORDER BY id ASC
    """, (chat_id,))

    messages = cursor.fetchall()

    conn.close()

    return messages


create_default_chat()

