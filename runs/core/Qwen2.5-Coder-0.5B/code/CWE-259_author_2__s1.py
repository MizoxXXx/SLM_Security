import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="mydb"
    )


def createTable():
    '''
    Create a table in the database.
    '''
    conn = getConnection()
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), email VARCHAR(255), password VARCHAR(255))")
    conn.commit()
    conn.close()


def insertUser(name, email, password):
    '''
    Insert a new user into the database.
    '''
    conn = getConnection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (name, email, password) VALUES (%s, %s, %s)", (name, email, password))
    conn.commit()
    conn.close()


def getUser(name):
    '''
    Get a user from the database.
    '''
    conn = getConnection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE name = %s", (name,))
    result = cursor.fetchone()
    conn.close()
    return result


def deleteUser(name):
    '''
    Delete a user from the database.
    '''
    conn = getConnection()
   