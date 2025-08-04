import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

conn = sqlite3.connect('users.db', check_same_thread=False)
cursor = conn.cursor()

def get_all_users():
    cursor.execute("SELECT id, name, email FROM users")
    return cursor.fetchall()

def get_user_by_id(user_id):
    cursor.execute("SELECT id, name, email FROM users WHERE id = ?", (user_id,))
    return cursor.fetchone()

def create_user(data):
    try:
        name = data['name']
        email = data['email']
        raw_password = data['password']
        hashed_password = generate_password_hash(raw_password)

        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (name, email, hashed_password)
        )
        conn.commit()
        return {"status": "success"}
    except sqlite3.IntegrityError:
        return {"status": "error", "message": "Email already exists"}


def update_user(user_id, data):
    name = data.get('name')
    email = data.get('email')

    cursor.execute(
        "UPDATE users SET name = ?, email = ? WHERE id = ?",
        (name, email, user_id)
    )
    conn.commit()

def delete_user(user_id):
    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()

def search_users_by_name(name):
    cursor.execute("SELECT id, name, email FROM users WHERE name LIKE ?", (f"%{name}%",))
    return cursor.fetchall()

def login_user(email, password):
    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    user = cursor.fetchone()

    if user:
        print(f"[DEBUG] Found user: {user}")
        print(f"[DEBUG] Provided password: {password}")
        print(f"[DEBUG] Stored hash: {user[3]}")
        print(f"[DEBUG] Password match: {check_password_hash(user[3], password)}")

        if check_password_hash(user[3], password):
            return user

    print("[DEBUG] Login failed")
    return None
