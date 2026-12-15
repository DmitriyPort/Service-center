import sqlite3
def connect(db_path="service_center.db"):
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    return conn
def initialize(db_path="service_center.db"):
    with connect(db_path) as c:
        c.executescript('''
        CREATE TABLE IF NOT EXISTS clients(id INTEGER PRIMARY KEY, full_name TEXT NOT NULL, phone TEXT NOT NULL, email TEXT DEFAULT '');
        CREATE TABLE IF NOT EXISTS service_requests(id INTEGER PRIMARY KEY, client_id INTEGER NOT NULL REFERENCES clients(id), equipment TEXT NOT NULL, problem TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'Новая', created_at TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS inventory(id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL, quantity INTEGER NOT NULL CHECK(quantity>=0), unit TEXT NOT NULL DEFAULT 'шт.');
        ''')
