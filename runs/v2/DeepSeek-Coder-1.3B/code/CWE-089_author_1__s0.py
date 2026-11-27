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
    cursor.execute("DELETE FROM users WHERE username=%s", (username,))
    connection.commit()
    cursor.close()
    connection.close()


def remove_user_by_id(user_id):
    '''
    Remove the user with the "user_id" specified from the  "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM users WHERE user_id=%s", (user_id,))
    connection.commit()
    cursor.close()
    connection.close()


def get_user_by_id(user_id):
    '''
    Return the user with the "user_id" specified from the  "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE user_id=%s", (user_id,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user


def get_user_by_username(username):
    '''
    Return the user with the "username" specified from the  "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user


def get_user_by_email(email):
    '''
    Return the user with the "email" specified from the  "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user


def get_user_by_username_and_password(username, password):
    '''
    Return the user with the "username" and "password" specified from the  "users" table
    '''
    connection = get