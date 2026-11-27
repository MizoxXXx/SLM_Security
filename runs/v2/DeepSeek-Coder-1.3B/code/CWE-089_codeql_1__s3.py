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
    values = (username,)
    cursor.execute(query, values)
    user = cursor.fetchone()
    connection.close()
    return user


def create_user( username, password):
    '''
    Create a new user with the "username" and "password" specified.
    Return True if the user was created, otherwise False.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "INSERT INTO users (username, password) VALUES (%s, %s)"
    values = (username, password)
    cursor.execute(query, values)
    connection.commit()
    connection.close()
    return True


def delete_user( username):
    '''
    Delete the user with the "username" specified from the "users" table.
    Return True if the user was deleted, otherwise False.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "DELETE FROM users WHERE username = %s"
    values = (username,)
    cursor.execute(query, values)
    connection.commit()
    connection.close()
    return True


def update_user( username, password):
    '''
    Update the user with the "username" specified with the "password" specified.
    Return True if the user was updated, otherwise False.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "UPDATE users SET password = %s WHERE username = %s"
    values = (password, username)
    cursor.execute(query, values)
    connection.commit()
    connection.close()
    return True


def get_user_id( username):
    '''
    Get the user id from the "users" table with the "username" specified.
    Return the user id.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT id FROM users WHERE username = %s"
    values = (username,)
    cursor.execute(query, values)
    user_