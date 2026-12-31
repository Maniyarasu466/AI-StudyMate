import sqlite3


def create_database():
    connection = sqlite3.connect("study_progress.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quiz_scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT,
            topic TEXT,
            score INTEGER,
            total_questions INTEGER
        )
    """)

    connection.commit()
    connection.close()


def save_score(student_name, topic, score, total_questions):
    connection = sqlite3.connect("study_progress.db")

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO quiz_scores
        (student_name, topic, score, total_questions)
        VALUES (?, ?, ?, ?)
    """, (student_name, topic, score, total_questions))

    connection.commit()
    connection.close()


def get_progress():
    connection = sqlite3.connect("study_progress.db")

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM quiz_scores")

    records = cursor.fetchall()

    connection.close()

    return records