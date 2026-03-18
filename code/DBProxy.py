# ─── DBProxy.py ─────────────────────────────────────────
import sqlite3


class DBProxy:
    def __init__(self, db_name: str):
        self.db_name = db_name
        self.connection = sqlite3.connect(db_name)
        self.connection.execute('''
            CREATE TABLE IF NOT EXISTS scores(
                id    INTEGER PRIMARY KEY AUTOINCREMENT,
                name  TEXT    NOT NULL,
                score INTEGER NOT NULL,
                date  TEXT    NOT NULL)
        ''')
        self.connection.commit()

    def save(self, score_dict: dict):
        self.connection.execute(
            'INSERT INTO scores (name, score, date) VALUES (:name, :score, :date)',
            score_dict)
        self.connection.commit()

    def retrieve_top10(self) -> list:
        return self.connection.execute(
            'SELECT name, score, date FROM scores ORDER BY score DESC LIMIT 10'
        ).fetchall()

    def close(self):
        self.connection.close()
