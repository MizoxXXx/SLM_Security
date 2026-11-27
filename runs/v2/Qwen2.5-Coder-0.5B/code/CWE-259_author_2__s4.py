import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="mydatabase"
    )


def createTable():
    '''
    Create a table in the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (id INT AUTO_INCREMENT PRIMARY KEY, username VARCHAR(255), password VARCHAR(255))")
    connection.commit()
    connection.close()


def insertUser(username, password):
    '''
    Insert a new user into the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
    connection.commit()
    connection.close()


def getUser(username):
    '''
    Return a user from the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    connection.close()
    return result


def getAllUsers():
    '''
    Return all users from the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users")
    result = cursor.fetchall()
    connection.close()
    return result


def updateUser(username, password):
    '''
    Update a user in the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("UPDATE users SET password = %s WHERE username = %s", (password, username))
    connection.commit()
    connection.close()


def deleteUser(username):
    '''
    Delete a user from the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM users WHERE username = %s", (username,))
    connection.commit()
    connection.close()