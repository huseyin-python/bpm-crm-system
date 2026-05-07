import sqlite3


def connect_db():
    connection = sqlite3.connect("crm.db")
    return connection


def create_tables():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            company TEXT NOT NULL,
            sector TEXT NOT NULL,
            budget INTEGER NOT NULL,
            urgency TEXT NOT NULL,
            status TEXT DEFAULT 'New',
            score INTEGER DEFAULT 0,
            priority TEXT DEFAULT 'Low',
            assigned_to TEXT DEFAULT 'Unassigned'
        )
    """)

    connection.commit()
    connection.close()


def add_lead(name, company, sector, budget, urgency):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO leads (name, company, sector, budget, urgency)
        VALUES (?, ?, ?, ?, ?)
    """, (name, company, sector, budget, urgency))

    connection.commit()
    connection.close()


def get_all_leads():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, name, company, sector, budget, urgency, status, score, priority, assigned_to
        FROM leads
    """)

    leads = cursor.fetchall()

    connection.close()
    return leads""