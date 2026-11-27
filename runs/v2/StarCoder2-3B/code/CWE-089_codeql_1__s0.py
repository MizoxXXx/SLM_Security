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
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user

def get_user_by_email(email):
    '''
    Get the information from the user with the "email" specified from the "users" table.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user

def get_user_by_id(id):
    '''
    Get the information from the user with the "id" specified from the "users" table.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE id = %s", (id,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user

def get_users():
    '''
    Get all the information from the "users" table.
    Return the list of users.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    cursor.close()
    connection.close()
    return users

def get_users_by_role(role):
    '''
    Get all the information from the "users" table with the "role" specified.
    Return the list of users.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE role = %s", (role,))
    users = cursor.fetchall()
    cursor.close()
    connection.close()
    return users

def get_users_by_role_and_status(role, status):
    '''
    Get all the information from the "users" table with the "role" and "status" specified.
    Return the list of users.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE role = %s AND status = %s", (role, status))
    users = cursor.fetchall()
   