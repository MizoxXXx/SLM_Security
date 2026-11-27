import mysql.connector


def get_connection():
    '''
    Return a connection to the database
    '''
    return mysql.connector.connect(host="localhost", user="", passwd="")


def remove_user(username):
    '''
    Remove the user with the "username" specified from the  "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "DELETE FROM users WHERE username = %s"
    cursor.execute(query, (username,))
    connection.commit()
    connection.close()


def add_user(username, password):
    '''
    Add a new user to the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "INSERT INTO users (username, password) VALUES (%s, %s)"
    cursor.execute(query, (username, password))
    connection.commit()
    connection.close()


def get_user(username):
    '''
    Return the user with the "username" specified from the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users WHERE username = %s"
    cursor.execute(query, (username,))
    result = cursor.fetchone()
    connection.close()
    return result


def get_all_users():
    '''
    Return all the users from the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users"
    cursor.execute(query)
    result = cursor.fetchall()
    connection.close()
    return result


def get_user_id(username):
    '''
    Return the user id with the "username" specified from the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT id FROM users WHERE username = %s"
    cursor.execute(query, (username,))
    result = cursor.fetchone()
    connection.close()
    return result


def get_user_id_from_password(username, password):
    '''
    Return the user id with the "username" and "password" specified from the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT id FROM users WHERE username = %s AND password = %s"
    cursor.execute(query, (username, password))
    result = cursor.fetchone()
    connection.close()
    return result


def get_user_id_from_username(username):
    '''
    Return the user id with the "username" specified from the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT id FROM users WHERE username = %s"
    cursor.execute(query, (username,))
    result = cursor.fetchone()
    connection.close()
    return result

