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
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user


def show_all_users():
    '''
    Get all the users from the "users" table.
    Return a list of all the users.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users"
    cursor.execute(query)
    users = cursor.fetchall()
    cursor.close()
    connection.close()
    return users


def show_all_users_with_name(name):
    '''
    Get all the users from the "users" table with the "name" specified.
    Return a list of all the users.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users WHERE name = %s"
    cursor.execute(query, (name,))
    users = cursor.fetchall()
    cursor.close()
    connection.close()
    return users


def show_all_users_with_email(email):
    '''
    Get all the users from the "users" table with the "email" specified.
    Return a list of all the users.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users WHERE email = %s"
    cursor.execute(query, (email,))
    users = cursor.fetchall()
    cursor.close()
    connection.close()
    return users


def show_all_users_with_phone(phone):
    '''
    Get all the users from the "users" table with the "phone" specified.
    Return a list of all the users.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users WHERE phone = %s"
    cursor.execute(query, (phone,))
    users = cursor.fetchall()
    cursor.close()
    connection.close()
    return users


def show_all_users_with_address(address):
    '''
    Get all the users from the "users" table with the "address" specified.
    Return a list of all the users.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users WHERE address = %s"
    cursor.execute(query, (address,))
    users = cursor.fetchall()
    cursor.close()
    connection.close()
    return users

