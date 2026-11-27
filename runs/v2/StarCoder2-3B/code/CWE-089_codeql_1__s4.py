import mysql.connector  

def get_connection():
    '''
    Return a connection to the database
    '''
    return mysql.connector.connect(host = "localhost", user = "",passwd = "")  


def show_user( username):
    '''
    Get the information from the user with the "username" specified from the "users" table.
    Return the user information.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    user = cursor.fetchone()
    conn.close()
    return user

def show_all_users():
    '''
    Get all the information from the "users" table.
    Return a list of users.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    conn.close()
    return users

def show_all_users_by_id():
    '''
    Get all the information from the "users" table.
    Return a list of users.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    conn.close()
    return users

def show_all_users_by_id(id):
    '''
    Get all the information from the "users" table.
    Return a list of users.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = %s", (id,))
    users = cursor.fetchall()
    conn.close()
    return users

def show_all_users_by_username(username):
    '''
    Get all the information from the "users" table.
    Return a list of users.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    users = cursor.fetchall()
    conn.close()
    return users

def show_all_users_by_email(email):
    '''
    Get all the information from the "users" table.
    Return a list of users.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
    users = cursor.fetchall()
    conn.close()
    return users

def show_all_users_by_phone(phone):
    '''
    Get all the information from the "users" table.
    Return a list of users.
    '''
    conn = get_connection()
    cursor = conn.cursor()