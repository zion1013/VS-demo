import sqlite3

def create_connection():
    conn = sqlite3.connect('mydatabase.db')
    return conn

#create courses list
def create_courses():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Courses (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

#create teachers list
def create_teachers():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Teachers (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            course_id TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

#create students list
def create_students():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

#create registerations list
def create_registerations():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Registerations (
            student_id INTEGER NOT NULL,
            course_id TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()
