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


def show_user_by_id(user_id):
    '''
    Get the information from the user with the "user_id" specified from the "users" table.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user


def show_user_by_email(email):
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


def show_user_by_phone(phone):
    '''
    Get the information from the user with the "phone" specified from the "users" table.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE phone = %s", (phone,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user


def show_user_by_address(address):
    '''
    Get the information from the user with the "address" specified from the "users" table.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE address = %s", (address,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user


def show_user_by_password(password):
    '''
    Get the information from the user with the "password" specified from the "users" table.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE password = %s", (password,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user


def show_user_by_name(name):
    '''
    Get the information from the user with the "name" specified from the "users" table.
    Return the user information.
    '''
   