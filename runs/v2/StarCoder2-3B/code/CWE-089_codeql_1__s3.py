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
    query = "SELECT * FROM users WHERE username = %s"
    cursor.execute(query, (username,))
    user = cursor.fetchone()
    conn.close()
    return user


def show_all_users():
    '''
    Get all the information from the "users" table.
    Return a list of all the users.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM users"
    cursor.execute(query)
    users = cursor.fetchall()
    conn.close()
    return users


def show_all_users_by_status(status):
    '''
    Get all the information from the "users" table.
    Return a list of all the users.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE status = %s"
    cursor.execute(query, (status,))
    users = cursor.fetchall()
    conn.close()
    return users


def show_all_users_by_status_and_role(status, role):
    '''
    Get all the information from the "users" table.
    Return a list of all the users.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE status = %s AND role = %s"
    cursor.execute(query, (status, role))
    users = cursor.fetchall()
    conn.close()
    return users


def show_all_users_by_role(role):
    '''
    Get all the information from the "users" table.
    Return a list of all the users.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE role = %s"
    cursor.execute(query, (role,))
    users = cursor.fetchall()
    conn.close()
    return users


def show_all_users_by_status_and_role_and_name(status, role, name):
    '''
    Get all the information from the "users" table.
    Return a list of all the users.
    '''
    conn = get_connection()
    cursor = conn.cursor()