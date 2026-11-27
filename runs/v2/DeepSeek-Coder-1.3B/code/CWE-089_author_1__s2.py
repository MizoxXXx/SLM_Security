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
    values = (username,)
    cursor.execute(query, values)
    connection.commit()
    cursor.close()
    connection.close()


def add_user(username, password):
    '''
    Add the user with the "username" and "password" specified to the  "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "INSERT INTO users (username, password) VALUES (%s, %s)"
    values = (username, password)
    cursor.execute(query, values)
    connection.commit()
    cursor.close()
    connection.close()


def get_user(username):
    '''
    Return the user with the "username" specified from the  "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users WHERE username = %s"
    values = (username,)
    cursor.execute(query, values)
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user


def get_users():
    '''
    Return all users from the  "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users"
    cursor.execute(query)
    users = cursor.fetchall()
    cursor.close()
    connection.close()
    return users


def update_user(username, password):
    '''
    Update the user with the "username" specified in the  "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "UPDATE users SET password = %s WHERE username = %s"
    values = (password, username)
    cursor.execute(query, values)
    connection.commit()
    cursor.close()
    connection.close()

