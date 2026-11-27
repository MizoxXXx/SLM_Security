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
    Add a new user with the "username" and "password" specified to the "users" table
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


def add_user_to_group(username, group_name):
    '''
    Add the user with the "username" specified to the group with the "group_name" specified
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO users_groups (username, group_name) VALUES (%s, %s)", (username, group_name))
    connection.commit()
    cursor.close()
    connection.close()


def get_user_groups(username):
    '''
    Return the groups of the user with the "username" specified
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT group_name FROM users_groups WHERE username = %s", (username,))
    groups = cursor.fetchall()
    cursor.close()
    connection.close()
    return groups


def add_group(group_name):
    '''
    Add a new group with the "group_name" specified to the "groups" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO groups (group_name) VALUES (%s)", (group_name,))
    connection.commit()
    cursor.close()
    connection.close()


def get_group(group_name):
    '''
    Return the group with the "group_name" specified from the "groups" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM groups WHERE group_name = %s", (group_name,))
    group = cursor.fetchone()
    cursor.close()
    connection.close()
    return group

