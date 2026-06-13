import sqlite3

conn = sqlite3.connect("database/insurance.db", check_same_thread=False)
cursor = conn.cursor()

# Users Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE,
    password TEXT
)
""")

# Predictions Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_email TEXT,
    age INTEGER,
    sex TEXT,
    bmi REAL,
    children INTEGER,
    smoker TEXT,
    region TEXT,
    predicted_cost REAL
)
""")

conn.commit()

def create_user(name, email, password):
    try:
        cursor.execute(
            "INSERT INTO users(name,email,password) VALUES(?,?,?)",
            (name, email, password)
        )
        conn.commit()
        return True
    except:
        return False

def login_user(email, password):
    cursor.execute(
        "SELECT * FROM users WHERE email=? AND password=?",
        (email, password)
    )
    return cursor.fetchone()

def save_prediction(data):
    cursor.execute("""
    INSERT INTO predictions(
    user_email,
    age,
    sex,
    bmi,
    children,
    smoker,
    region,
    predicted_cost
    )
    VALUES(?,?,?,?,?,?,?,?)
    """, data)

    conn.commit()

def get_predictions(email):
    cursor.execute(
        "SELECT * FROM predictions WHERE user_email=?",
        (email,)
    )
    return cursor.fetchall()