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
    cursor.execute("DELETE FROM users WHERE username=%s", (username,))
    conn.commit()
    cursor.close()
    conn.close()

def remove_user_from_group(username, group):
    '''
    Remove the user with the "username" specified from the  "users" table
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM groups WHERE username=%s AND group_name=%s", (username, group))
    conn.commit()
    cursor.close()
    conn.close()

def get_user_from_group(username, group):
    '''
    Return the user with the "username" specified from the  "users" table
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM groups WHERE username=%s AND group_name=%s", (username, group))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return row

def get_user_from_username(username):
    '''
    Return the user with the "username" specified from the  "users" table
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return row

def get_user_from_email(email):
    '''
    Return the user with the "email" specified from the  "users" table
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return row

def get_user_from_id(id):
    '''
    Return the user with the "id" specified from the  "users" table
    '''
    conn = get_connection()
    cursor = conn.cursor