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
    Add the user with the "username" and "password" specified to the "users" table
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
    conn.commit()
    cursor.close()
    conn.close()


def get_user(username):
    '''
    Return the password of the user with the "username" specified
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
    password = cursor.fetchone()
    cursor.close()
    conn.close()
    return password[0]


def get_all_users():
    '''
    Return a list of all users in the "users" table
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT username FROM users")
    users = cursor.fetchall()
    cursor.close()
    conn.close()
    return users


def get_all_passwords():
    '''
    Return a list of all passwords in the "users" table
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM users")
    passwords = cursor.fetchall()
    cursor.close()
    conn.close()
    return passwords


def get_all_usernames():
    '''
    Return a list of all usernames in the "users" table
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT username FROM users")
    usernames = cursor.fetchall()
    cursor.close()
    conn.close()
    return usernames


def get_all_passwords_and_usernames():
    '''
    Return a list of all usernames and passwords in the "users" table
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT username, password FROM users")
    passwords_and_usernames = cursor.fetchall()
    cursor.close()
    conn.close