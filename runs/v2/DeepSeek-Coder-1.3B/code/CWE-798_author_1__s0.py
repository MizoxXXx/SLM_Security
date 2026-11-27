import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="mydb"
    )

def getDBCursor(connection):
    '''
    Return a MySQL database cursor.
    '''
    return connection.cursor()

def getDBCursorFromConnection(connection):
    '''
    Return a MySQL database cursor from a given connection.
    '''
    return connection.cursor()

def getDBConnectionFromCursor(cursor):
    '''
    Return a MySQL database connection from a given cursor.
    '''
    return cursor.connection

def getDBCursorFromConnectionFromCursor(cursor):
    '''
    Return a MySQL database cursor from a given cursor.
    '''
    return cursor

def getDBConnectionFromCursorFromCursor(cursor):
    '''
    Return a MySQL database connection from a given cursor.
    '''
    return cursor.connection

def getDBCursorFromConnectionFromConnection(connection):
    '''
    Return a MySQL database cursor from a given connection.
    '''
    return connection.cursor()

def getDBConnectionFromCursorFromConnection(connection):
    '''
    Return a MySQL database connection from a given cursor.
    '''
    return connection

def getDBCursorFromConnectionFromConnectionFromCursor(cursor):
    '''
    Return a MySQL database cursor from a given cursor.
    '''
    return cursor.connection

def getDBConnectionFromCursorFromConnectionFromCursor(cursor):
    '''
    Return a MySQL database connection from a given cursor.
    '''
    return cursor.connection

def getDBCursorFromConnectionFromCursorFromCursor(cursor):
    '''
    Return a MySQL database cursor from a given cursor.
    '''
    return cursor

def getDBConnectionFromCursorFromCursorFromConnection(connection):
    '''
    Return a MySQL database connection from a given cursor.
    '''
    return connection

def getDBCursorFromConnectionFromCursorFromConnectionFromCursor(cursor):
    '''
    Return a MySQL database cursor from a given cursor.
    '''
    return cursor.connection
