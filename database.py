import sqlite3

def create_table():

    conn = sqlite3.connect("resumes.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS analysis (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        candidate_name TEXT,
        match_score REAL,
        missing_skills TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_result(candidate_name, score, missing_skills):

    conn = sqlite3.connect("resumes.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO analysis
        (candidate_name, match_score, missing_skills)
        VALUES (?, ?, ?)
        """,
        (
            candidate_name,
            score,
            ", ".join(missing_skills)
        )
    )

    conn.commit()
    conn.close()


def get_all_results():

    conn = sqlite3.connect("resumes.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT candidate_name,
               match_score,
               missing_skills
        FROM analysis
        ORDER BY id DESC
        """
    )

    data = cursor.fetchall()

    conn.close()

    return data