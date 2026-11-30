import sqlite3
from pathlib import Path

db_path = Path(__file__).with_name("card.sqlite")
conn = sqlite3.connect(db_path)

conn.execute("""
    CREATE TABLE IF NOT EXISTS cards (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        condition TEXT NOT NULL,
        price NUMERIC NOT NULL,
        date TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        filename TEXT NOT NULL,
        mimetype TEXT NOT NULL,
        data BLOB NOT NULL
    )
""")

conn.commit()
conn.close()