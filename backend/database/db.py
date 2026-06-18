import sqlite3

DB_NAME = "lecture_history.db"


def init_db():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS lectures (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            transcript TEXT,
            notes TEXT,
            flashcards TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_lecture(
    title,
    transcript,
    notes,
    flashcards
):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO lectures
        (
            title,
            transcript,
            notes,
            flashcards
        )
        VALUES (?, ?, ?, ?)
    """,
    (
        title,
        transcript,
        notes,
        flashcards
    ))

    conn.commit()
    conn.close()

def get_all_lectures():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, title
        FROM lectures
        ORDER BY id DESC
    """)

    lectures = cursor.fetchall()

    conn.close()

    return lectures


def get_lecture_by_id(lecture_id):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM lectures
        WHERE id = ?
    """, (lecture_id,))

    lecture = cursor.fetchone()

    conn.close()

    return lecture