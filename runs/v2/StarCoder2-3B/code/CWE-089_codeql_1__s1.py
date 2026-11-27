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
    cursor.close()
    conn.close()
    return user

def show_user_by_id( user_id):
    '''
    Get the information from the user with the "user_id" specified from the "users" table.
    Return the user information.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
    user = cursor.fetchone()
    cursor.close()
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
    cursor.close()
    conn.close()
    return users

def show_all_users_by_username(username):
    '''
    Get all the information from the "users" table.
    Return a list of users.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username LIKE %s", (username,))
    users = cursor.fetchall()
    cursor.close()
    conn.close()
    return users

def show_all_users_by_email(email):
    '''
    Get all the information from the "users" table.
    Return a list of users.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE email LIKE %s", (email,))
    users = cursor.fetchall()
    cursor.close()
    conn.close()
    return users

def show_all_users_by_first_name(first_name):
    '''
    Get all the information from the "users" table.
    Return a list of users.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE first_name LIKE %s", (first_name,))
    users = cursor.fetchall()
    cursor.close()
    conn.close()
    return users