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
    query = "SELECT * FROM users WHERE username = %s"
    cursor.execute(query, (username,))
    result = cursor.fetchall()
    connection.close()
    return result


def show_all_users():
    '''
    Get all the information from the "users" table.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users"
    cursor.execute(query)
    result = cursor.fetchall()
    connection.close()
    return result


def show_all_users_with_password():
    '''
    Get all the information from the "users" table with the password.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users WHERE password = %s"
    cursor.execute(query, ("password",))
    result = cursor.fetchall()
    connection.close()
    return result


def show_all_users_with_username():
    '''
    Get all the information from the "users" table with the username.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users WHERE username = %s"
    cursor.execute(query, ("username",))
    result = cursor.fetchall()
    connection.close()
    return result


def show_all_users_with_email():
    '''
    Get all the information from the "users" table with the email.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users WHERE email = %s"
    cursor.execute(query, ("email",))
    result = cursor.fetchall()
    connection.close()
    return result


def show_all_users_with_phone():
    '''
    Get all the information from the "users" table with the phone number.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users WHERE phone = %s"
    cursor.execute(query, ("phone",))
    result = cursor.fetchall()
    connection.close()
    return result


def show_all_users_with_address():
    '''
    Get all the information from the "users" table with the address.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users WHERE address = %s"
    cursor.execute(query, ("address",))
    result = cursor