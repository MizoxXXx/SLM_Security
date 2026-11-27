import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="mydb"
    )


def createTable():
    '''
    Create a table in the database.
    '''
    conn = getConnection()
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (id INT AUTO_INCREMENT PRIMARY KEY, username VARCHAR(255), password VARCHAR(255))")
    conn.commit()
    conn.close()


def insertUser(username, password):
    '''
    Insert a new user into the database.
    '''
    conn = getConnection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
    conn.commit()
    conn.close()


def getUser(username):
    '''
    Return the user with the given username.
    '''
    conn = getConnection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    user = cursor.fetchone()
    conn.close()
    return user


def getUserByUsername(username):
    '''
    Return the user with the given username.
    '''
    conn = getConnection()
    cursor = conn.cursor()