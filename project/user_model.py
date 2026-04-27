from db import get_connection

# LOGIN QUERY
def get_user(username, password):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM users2 WHERE username=%s AND password=%s"
    cursor.execute(query, (username, password))
    user = cursor.fetchone()

    conn.close()
    return user

# INSERT USER
def add_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    query = "INSERT INTO users2 (username, password) VALUES (%s, %s)"
    cursor.execute(query, (username, password))

    conn.commit()
    conn.close()