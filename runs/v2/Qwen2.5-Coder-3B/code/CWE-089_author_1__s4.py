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


def remove_user_by_id(user_id):
    '''
    Remove the user with the "user_id" specified from the  "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
    connection.commit()
    cursor.close()
    connection.close()


def get_user_by_id(user_id):
    '''
    Return the user with the "user_id" specified from the  "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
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
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user


def get_all_users():
    '''
    Return all the users from the  "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    cursor.close()
    connection.close()
    return users


def add_user(username, password):
    '''
    Add a new user to the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
    connection.commit()
    cursor.close()
    connection.close()


def update_user(user_id, username, password):
    '''
    Update the user with the "user_id" specified from the  "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("UPDATE users SET username = %s, password = %s WHERE id = %s", (username, password, user_id))
    connection.commit()
    cursor.close()
    connection.close()


def get_all_users_with_password():
    '''
    Return all the users from the  "users" table
    '''
   