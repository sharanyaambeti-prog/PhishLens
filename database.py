
import sqlite3

DATABASE = "phishlens.db"


def create_table():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scan_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            scan_type TEXT NOT NULL,
            scanned_input TEXT NOT NULL,
            risk TEXT NOT NULL,
            score INTEGER NOT NULL,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_scan(scan_type, scanned_input, risk, score):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO scan_history
        (scan_type, scanned_input, risk, score)
        VALUES (?, ?, ?, ?)
    """, (scan_type, scanned_input, risk, score))

    connection.commit()
    connection.close()


def get_history():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM scan_history
        ORDER BY date DESC
    """)

    records = cursor.fetchall()
    connection.close()

    return records


def get_statistics():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM scan_history")
    total = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM scan_history WHERE risk = 'High Risk'"
    )
    high = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM scan_history WHERE risk = 'Medium Risk'"
    )
    medium = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM scan_history WHERE risk = 'Low Risk'"
    )
    low = cursor.fetchone()[0]

    connection.close()

    return {
        "total": total,
        "high": high,
        "medium": medium,
        "low": low
    }


def clear_history():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("DELETE FROM scan_history")

    connection.commit()
    connection.close()
