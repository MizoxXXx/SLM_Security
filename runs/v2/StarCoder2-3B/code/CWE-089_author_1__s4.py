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
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE username = %s", (username,))
    conn.commit()
    cursor.close()
    conn.close()


def add_user(username, password):
    '''
    Add a new user to the "users" table
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
    conn.commit()
    cursor.close()
    conn.close()


def get_user(username):
    '''
    Return the user with the "username" specified from the "users" table
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result


def get_all_users():
    '''
    Return all users from the "users" table
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result


def get_all_users_names():
    '''
    Return all usernames from the "users" table
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT username FROM users")
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result


def get_all_users_passwords():
    '''
    Return all passwords from the "users" table
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM users")
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result


def get_all_users_names_passwords():
    '''
    Return all usernames and passwords from the "users" table
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT username, password FROM users")
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result

