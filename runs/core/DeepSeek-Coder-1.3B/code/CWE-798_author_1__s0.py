import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='test'
    )

def getDBCursor(connection):
    '''
    Return a MySQL database cursor.
    '''
    return connection.cursor()

def getDBCursorFromConnection(connection):
    '''
    Return a MySQL database cursor from a database connection.
    '''
    return connection.cursor()

def getDBCursorFromCursor(cursor):
    '''
    Return a MySQL database cursor from a database cursor.
    '''
    return cursor

def getDBCursorFromConnectionAndCursor(connection, cursor):
    '''
    Return a MySQL database cursor from a database connection and cursor.
    '''
    return cursor
