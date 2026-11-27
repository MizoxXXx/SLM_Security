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


def add_user(username, password, email, first_name, last_name):
    '''
    Add a user to the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "INSERT INTO users (username, password, email, first_name, last_name) VALUES (%s, %s, %s, %s, %s)"
    cursor.execute(query, (username, password, email, first_name, last_name))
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
    user = cursor.fetchone()
    connection.close()
    return user


def get_users():
    '''
    Return all users from the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users"
    cursor.execute(query)
    users = cursor.fetchall()
    connection.close()
    return users


def get_user_id(username):
    '''
    Return the user id of the user with the "username" specified from the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT id FROM users WHERE username = %s"
    cursor.execute(query, (username,))
    user_id = cursor.fetchone()
    connection.close()
    return user_id


def get_user_by_id(user_id):
    '''
    Return the user with the "user_id" specified from the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users WHERE id = %s"
    cursor.execute(query, (user_id,))
    user = cursor.fetchone()
    connection.close()
    return user


def get_user_by_email(email):
    '''
    Return the user with the "email" specified from the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users WHERE email = %s"
    cursor.execute(query, (email,))
    user = cursor.fetchone()
    connection.close()
   