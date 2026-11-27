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

def remove_user_from_all_groups(username):
    '''
    Remove the user with the "username" specified from all the groups
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM groups WHERE username = %s", (username,))
    conn.commit()
    cursor.close()
    conn.close()

def remove_group(groupname):
    '''
    Remove the group with the "groupname" specified from the  "groups" table
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM groups WHERE groupname = %s", (groupname,))
    conn.commit()
    cursor.close()
    conn.close()

def remove_group_from_all_users(groupname):
    '''
    Remove the group with the "groupname" specified from all the users
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE groupname = %s", (groupname,))
    conn.commit()
    cursor.close()
    conn.close()

def remove_group_from_all_groups(groupname):
    '''
    Remove the group with the "groupname" specified from all the groups
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM groups WHERE groupname = %s", (groupname,))
    conn.commit()
    cursor.close()
    conn.close()

def remove_group_from_all_users_and_groups(groupname):
    '''
    Remove the group with the "groupname" specified from all the users and groups
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE groupname = %s", (groupname,))