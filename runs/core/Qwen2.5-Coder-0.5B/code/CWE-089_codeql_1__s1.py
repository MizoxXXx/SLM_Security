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
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users WHERE username = %s"
    cursor.execute(query, (username,))
    result = cursor.fetchall()
    connection.close()
    return result


def add_user(username, password, email):
    '''
    Add a new user to the database with the specified username, password, and email.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "INSERT INTO users (username, password, email) VALUES (%s, %s, %s)"
    cursor.execute(query, (username, password, email))
    connection.commit()
    connection.close()
    return show_user(username)


def delete_user(username):
    '''
    Delete the user with the specified username from the database.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "DELETE FROM users WHERE username = %s"
    cursor.execute(query, (username,))
    connection.commit()
    connection.close()
    return show_user(username)