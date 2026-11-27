import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="test"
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

def getDBCursorFromConnectionAndClose(connection):
    '''
    Return a MySQL database cursor from a database connection and close the connection.
    '''
    cursor = connection.cursor()
    connection.close()
    return cursor

def getDBCursorFromConnectionAndCloseAndReturn(connection):
    '''
    Return a MySQL database cursor from a database connection and close the connection.
    '''
    cursor = connection.cursor()
    connection.close()
    return cursor, connection

def getDBCursorFromConnectionAndCloseAndReturnTuple(connection):
    '''
    Return a MySQL database cursor from a database connection and close the connection.
    '''
    cursor = connection.cursor()
    connection.close()
    return cursor, connection

def getDBCursorFromConnectionAndCloseAndReturnTupleAndReturn(connection):
    '''
    Return a MySQL database cursor from a database connection and close the connection.
    '''
    cursor = connection.cursor()
    connection.close()
    return cursor, connection

def getDBCursorFromConnectionAndCloseAndReturnTupleAndReturnTuple(connection):
    '''
    Return a MySQL database cursor from a database connection and close the connection.
    '''
    cursor = connection.cursor()
    connection.close()
    return cursor, connection

def getDBCursorFromConnectionAndCloseAndReturnTupleAndReturnTupleAndReturn(connection):
    '''
    Return a MySQL database cursor from a database connection and close the connection.
    '''
    cursor = connection.cursor()
    connection.close()
    return cursor, connection

def getDBCursorFromConnectionAndCloseAndReturnTupleAndReturnTupleAndReturnTuple(connection):
    '''
    Return a MySQL database cursor from a database connection and close the connection.
    '''