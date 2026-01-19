
import sqlite3

def get_connection():
    return sqlite3.connect("staysmart.db", check_same_thread=False)

def init_db():
    conn = get_connection()
    c = conn.cursor()

    c.execute("""CREATE TABLE IF NOT EXISTS admin (
        username TEXT PRIMARY KEY,
        password TEXT
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, email TEXT, phone TEXT,
        college TEXT, room TEXT, join_date TEXT
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS rooms (
        room TEXT PRIMARY KEY,
        capacity INTEGER,
        occupied INTEGER
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS fees (
        student_id INTEGER,
        total REAL, paid REAL, pending REAL, last_date TEXT
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS complaints (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT, description TEXT, date TEXT, status TEXT
    )""")

    c.execute("INSERT OR IGNORE INTO admin VALUES ('admin', 'admin')")
    conn.commit()
    conn.close()
