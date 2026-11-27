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

def show_all_users():
    '''
    Get all the information from the "users" table.
    Return a list of all the users.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    cursor.close()
    conn.close()
    return users

def show_all_users_with_id():
    '''
    Get all the information from the "users" table.
    Return a list of all the users.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    cursor.close()
    conn.close()
    return users

def show_all_users_with_id_and_username():
    '''
    Get all the information from the "users" table.
    Return a list of all the users.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    cursor.close()
    conn.close()
    return users

def show_all_users_with_id_and_username_and_email():
    '''
    Get all the information from the "users" table.
    Return a list of all the users.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    cursor.close()
    conn.close()
    return users

def show_all_users_with_id_and_username_and_email_and_phone():
    '''
    Get all the information from the "users" table.
    Return a list of all the users.
    '''
    conn