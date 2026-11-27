import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="test"
    )

def getDBCursor():
    '''
    Return a MySQL database cursor.
    '''
    return getDBConnection().cursor()

def closeDBConnection():
    '''
    Close the MySQL database connection.
    '''
    getDBConnection().close()

def createTable():
    '''
    Create a table in the database.
    '''
    cursor = getDBCursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            email VARCHAR(255) NOT NULL UNIQUE,
            password VARCHAR(255) NOT NULL
        )
    ''')
    closeDBConnection()

def insertUser(name, email, password):
    '''
    Insert a new user into the database.
    '''
    cursor = getDBCursor