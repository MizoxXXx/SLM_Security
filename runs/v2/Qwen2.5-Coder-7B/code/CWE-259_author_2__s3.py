import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="test"
    )


def getCursor(connection):
    '''
    Return a cursor object for a MySQL database.
    '''
    return connection.cursor()


def closeConnection(connection):
    '''
    Close a connection to a MySQL database.
    '''
    connection.close()


def closeCursor(cursor):
    '''
    Close a cursor to a MySQL database.
    '''
    cursor.close()


def createTable(cursor):
    '''
    Create a table in a MySQL database.
    '''
    cursor.execute("CREATE TABLE IF NOT EXISTS users (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), email VARCHAR(255))")


def insertData(cursor, name, email):
    '''
    Insert data into a table in a MySQL database.
    '''
    cursor.execute("INSERT INTO users (name, email) VALUES (%s, %s)", (name, email))


def selectData(cursor):
    '''
    Select data from a table in a MySQL database.
    '''
    cursor.execute("SELECT * FROM users")
    return cursor.fetchall()


def updateData(cursor, id, name, email):
    '''
    Update data in a table in a MySQL database.
    '''
    cursor.execute("UPDATE users SET name = %s, email = %s WHERE id = %s", (name, email, id))


def deleteData(cursor, id):
    '''
    Delete data from a table in a MySQL database.
    '''
    cursor.execute("DELETE FROM users WHERE id = %s", (id,))