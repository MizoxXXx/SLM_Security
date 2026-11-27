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
    cursor.execute("DELETE FROM users WHERE username = %s", (username,))
    connection.commit()
    cursor.close()
    connection.close()


def add_user(username, password):
    '''
    Add the user with the "username" and "password" specified to the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
    connection.commit()
    cursor.close()
    connection.close()


def get_user(username):
    '''
    Return the user with the "username" specified from the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user


def get_all_users():
    '''
    Return all the users from the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    cursor.close()
    connection.close()
    return users


def get_user_id(username):
    '''
    Return the user id with the "username" specified from the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT id FROM users WHERE username = %s", (username,))
    user_id = cursor.fetchone()
    cursor.close()
    connection.close()
    return user_id


def get_user_id_by_password(username, password):
    '''
    Return the user id with the "username" and "password" specified from the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT id FROM users WHERE username = %s AND password = %s", (username, password))
    user_id = cursor.fetchone()
    cursor.close()
    connection.close()
    return user_id


def get_user_id_by_email(email):
    '''
    Return the user id with the "email" specified from the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT id FROM users WHERE email = %s", (email,))
    user_id = cursor.fetchone()
    cursor.close()
    connection.close()
    return user_id

