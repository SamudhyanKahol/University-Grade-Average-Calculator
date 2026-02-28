import sqlite3 as sq

DB_NAME = "grades.db"


def get_connection():
    return sq.connect(DB_NAME)


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS modules (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                credits INTEGER NOT NULL,
                score REAL,
                prediction INTEGER DEFAULT 0
            )
        """)
        # Check if prediction column exists
        cursor = conn.execute("PRAGMA table_info(modules)")
        columns = [row[1] for row in cursor.fetchall()]

        if "prediction" not in columns:
            conn.execute("ALTER TABLE modules ADD COLUMN prediction INTEGER DEFAULT 0")
def add_module(name, credits, score,prediction):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO modules (name, credits, score, prediction)
            VALUES (?, ?, ?, ?)
        """, (name, credits, score, prediction))

def get_all_modules():
    with get_connection() as conn:
        cursor = conn.execute("SELECT id, name, credits, score, prediction FROM modules")
        rows = cursor.fetchall()
    return rows

def update_module(id, name, credits, score,prediction):
    with get_connection() as conn:
        conn.execute("""
            UPDATE modules
            SET name = ?, credits = ?, score = ?, prediction = ?
            WHERE id = ?
        """, (name, credits, score, prediction, id))

def delete_module(id):
    with get_connection() as conn:
        conn.execute("""
            DELETE FROM modules
            WHERE id = ?
        """, (id,))