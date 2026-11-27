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
    cursor.close()
    connection.close()


def remove_user_from_group(username, group_name):
    '''
    Remove the user with the "username" specified from the  "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "DELETE FROM users_groups WHERE username = %s AND group_name = %s"
    cursor.execute(query, (username, group_name))
    connection.commit()
    cursor.close()
    connection.close()


def remove_group(group_name):
    '''
    Remove the group with the "group_name" specified from the  "groups" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "DELETE FROM groups WHERE group_name = %s"