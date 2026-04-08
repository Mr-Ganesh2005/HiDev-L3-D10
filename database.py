import sqlite3
from contextlib import contextmanager
from typing import List, Dict, Any

DB_NAME = "recommender.db"

@contextmanager
def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()

def init_db():
    with get_db() as conn:
        cursor = conn.cursor()
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT NOT NULL
        )''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS content (
            content_id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            type TEXT NOT NULL,
            tags TEXT NOT NULL
        )''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS interactions (
            interaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            content_id INTEGER,
            interaction_type TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(user_id),
            FOREIGN KEY(content_id) REFERENCES content(content_id)
        )''')
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS skills (
            skill_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            skill_name TEXT NOT NULL,
            proficiency INTEGER,
            FOREIGN KEY(user_id) REFERENCES users(user_id)
        )''')
        conn.commit()

def fetch_user_history(user_id: int) -> List[Dict[str, Any]]:
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT content_id, interaction_type FROM interactions WHERE user_id = ?", (user_id,))
        return [dict(row) for row in cursor.fetchall()]

def fetch_all_content() -> List[Dict[str, Any]]:
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM content")
        return [dict(row) for row in cursor.fetchall()]

def insert_feedback(user_id: int, content_id: int, interaction_type: str):
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO interactions (user_id, content_id, interaction_type) 
            VALUES (?, ?, ?)
        """, (user_id, content_id, interaction_type))
        conn.commit()
