import sqlite3
from pathlib import Path

DB_FILE = Path(__file__).parent / 'jobs.db'

class JobDB:
    def __init__(self):
        self.conn = sqlite3.connect(DB_FILE)
        self.create_table()

    def create_table(self):
        c = self.conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                host TEXT,
                command TEXT,
                status TEXT,
                retries INTEGER DEFAULT 0
            )
        ''')
        self.conn.commit()

    def add_job(self, host, command):
        c = self.conn.cursor()
        c.execute('INSERT INTO jobs (host, command, status) VALUES (?, ?, ?)', (host, command, 'PENDING'))
        self.conn.commit()

    def fetch_pending(self):
        c = self.conn.cursor()
        c.execute('SELECT id, host, command, status, retries FROM jobs WHERE status != "COMPLETED"')
        return c.fetchall()

    def update_job(self, job_id, status=None, retries=None):
        c = self.conn.cursor()
        if status:
            c.execute('UPDATE jobs SET status=? WHERE id=?', (status, job_id))
        if retries is not None:
            c.execute('UPDATE jobs SET retries=? WHERE id=?', (retries, job_id))
        self.conn.commit()
