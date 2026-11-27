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
    connection.close()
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
    connection.close()
    return users


def show_all_users_by_name(name):
    '''
    Get all the information from the users with the "name" specified from the "users" table.
    Return the users information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE name = %s", (name,))
    users = cursor.fetchall()
    connection.close()
    return users


def show_all_users_by_username(username):
    '''
    Get all the information from the users with the "username" specified from the "users" table.
    Return the users information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    users = cursor.fetchall()
    connection.close()
    return users


def show_all_users_by_email(email):
    '''
    Get all the information from the users with the "email" specified from the "users" table.
    Return the users information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
    users = cursor.fetchall()
    connection.close()
    return users


def show_all_users_by_phone(phone):
    '''
    Get all the information from the users with the "phone" specified from the "users" table.
    Return the users information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE phone = %s", (phone,))
    users = cursor.fetchall()
    connection.close()
    return users


def show_all_users_by_address(address):
    '''
    Get all the information from the users with the "address" specified from the "users" table.
    Return the users information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE address = %s", (address,))
    users = cursor.fetchall()
   