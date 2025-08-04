import sqlite3

conn = sqlite3.connect('users.db')
cursor = conn.cursor()

cursor.execute("SELECT id, name, email, password FROM users WHERE email = ?", ("john@example.com",))
rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()
