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
    return user


def show_all_users():
    '''
    Get all the information from the users from the "users" table.
    Return the users information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    return users


def show_user_by_id( user_id):
    '''
    Get the information from the user with the "user_id" specified from the "users" table.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
    user = cursor.fetchone()
    return user


def show_all_user_by_id():
    '''
    Get all the information from the users from the "users" table.
    Return the users information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    return users


def show_user_by_name( user_name):
    '''
    Get the information from the user with the "user_name" specified from the "users" table.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE user_name = %s", (user_name,))
    user = cursor.fetchone()
    return user


def show_all_user_by_name():
    '''
    Get all the information from the users from the "users" table.
    Return the users information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    return users


def show_user_by_email( user_email):
    '''
    Get the information from the user with the "user_email" specified from the "users" table.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE user_email = %s", (user_email,))
    user = cursor.fetchone()
    return user


def show_all_user_by_email():
    '''
    Get all the information from the users from the "users" table.
    Return the users information.
    '''
    connection = get_connection()
    cursor = connection