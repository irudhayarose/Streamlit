import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Rose@0530",
        database="crud_db3"
    )

# LOGIN
def login_user(username, password):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM users2 WHERE username=%s AND password=%s"
    cursor.execute(query, (username, password))
    user = cursor.fetchone()

    conn.close()
    return user

# ADD NEW USER (Record)
def insert_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    

    query = "INSERT INTO users2 (username, password) VALUES (%s, %s)"
    cursor.execute(query, (username, password))

    conn.commit()
    conn.close()