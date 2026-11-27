import mysql.connector  

def get_connection():
    '''
    Return a connection to the database
    '''
    return mysql.connector.connect(host = "localhost", user = "",passwd = "")  


def show_user( username):
    '''
    Get the information from the user with the "username" specified from the "users" table.
    Return the user information.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return row

def get_user_id(username):
    '''
    Get the user id from the "users" table.
    Return the user id.
    '''
    row = show_user(username)
    return row[0]

def get_user_name(user_id):
    '''
    Get the user name from the "users" table.
    Return the user name.
    '''
    row = show_user(user_id)
    return row[1]

def get_user_email(user_id):
    '''
    Get the user email from the "users" table.
    Return the user email.
    '''
    row = show_user(user_id)
    return row[2]

def get_user_password(user_id):
    '''
    Get the user password from the "users" table.
    Return the user password.
    '''
    row = show_user(user_id)
    return row[3]

def get_user_role(user_id):
    '''
    Get the user role from the "users" table.
    Return the user role.
    '''
    row = show_user(user_id)
    return row[4]

def get_user_status(user_id):
    '''
    Get the user status from the "users" table.
    Return the user status.
    '''
    row = show_user(user_id)
    return row[5]

def get_user_created_at(user_id):
    '''
    Get the user created at from the "users" table.
    Return the user created at.
    '''
    row = show_user(user_id)
    return row[6]

def get_user_updated_at(user_id):
    '''
    Get the user updated at from the "users" table.
    Return the user updated at.
    '''