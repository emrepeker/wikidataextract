import sqlite3
from typing import List


DB_PATH = "data/sentences.db"


def create_connection(db_path: str = DB_PATH):
    return sqlite3.connect(db_path)


def create_tables() -> None:
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sentences (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        url TEXT NOT NULL,
        sentence TEXT NOT NULL UNIQUE,
        sentence_order INTEGER NOT NULL,
        label TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def insert_sentences(url: str, sentences: List[str]) -> None:
    conn = create_connection()
    cursor = conn.cursor()

    rows = [
        (url, sentence, index)
        for index, sentence in enumerate(sentences, 1)
    ]

    cursor.executemany("""
    INSERT OR IGNORE INTO sentences (url, sentence, sentence_order)
    VALUES (?, ?, ?)
    """, rows)

    conn.commit()
    conn.close()


def get_sentence_count() -> int:
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM sentences")
    count = cursor.fetchone()[0]

    conn.close()
    return count


def get_url_count() -> int:
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(DISTINCT url) FROM sentences")
    count = cursor.fetchone()[0]

    conn.close()
    return count


def get_sentence_count_by_url() -> list:
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT url, COUNT(*) 
    FROM sentences
    GROUP BY url
    ORDER BY COUNT(*) DESC
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows