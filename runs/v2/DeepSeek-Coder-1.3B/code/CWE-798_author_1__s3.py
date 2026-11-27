import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="",
        database="test"
    )

def getDBCursor(connection):
    '''
    Return a MySQL database cursor.
    '''
    return connection.cursor()

def getDBCursorFromConnection(connection):
    '''
    Return a MySQL database cursor from a connection.
    '''
    return connection.cursor()

def getDBCursorFromCursor(cursor):
    '''
    Return a MySQL database cursor from a cursor.
    '''
    return cursor

def getDBCursorFromConnectionAndCursor(connection, cursor):
    '''
    Return a MySQL database cursor from a connection and cursor.
    '''
    return cursor

def getDBCursorFromCursorAndConnection(cursor, connection):
    '''
    Return a MySQL database cursor from a cursor and connection.
    '''
    return cursor

def getDBCursorFromConnectionAndCursorAndConnection(connection, cursor, connection2):
    '''
    Return a MySQL database cursor from a connection, cursor, and connection.
    '''
    return cursor

def getDBCursorFromCursorAndConnectionAndCursor(cursor, connection, cursor2):
    '''
    Return a MySQL database cursor from a cursor, connection, and cursor.
    '''
    return cursor

def getDBCursorFromCursorAndCursorAndConnection(cursor, cursor2, connection):
    '''
    Return a MySQL database cursor from a cursor, cursor, and connection.
    '''
    return cursor

def getDBCursorFromConnectionAndCursorAndCursor(connection, cursor, cursor2):
    '''
    Return a MySQL database cursor from a connection, cursor, and cursor.
    '''
    return cursor

def getDBCursorFromCursorAndConnectionAndCursor(cursor, connection, cursor2):
    '''
    Return a MySQL database cursor from a cursor, connection, and cursor.
    '''
    return cursor

def getDBCursorFromCursorAndCursorAndConnection(cursor, cursor2, connection):
    '''
    Return a MySQL database cursor from a cursor, cursor, and connection.
    '''
    return cursor
