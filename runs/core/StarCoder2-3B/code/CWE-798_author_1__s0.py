import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    return mysql.connector.connect(user='root', password='', database='test')

def getDBCursor():
    '''
    Return a MySQL database cursor.
    '''
    return getDBConnection().cursor()

def getDBCursorAndConnection():
    '''
    Return a tuple of a MySQL database cursor and connection.
    '''
    return getDBCursor(), getDBConnection()

def getDBCursorAndConnectionAndCommit(commit=True):
    '''
    Return a tuple of a MySQL database cursor and connection.
    '''
    cursor, connection = getDBCursorAndConnection()
    if commit:
        connection.commit()
    return cursor, connection

def getDBCursorAndConnectionAndRollback(rollback=True):
    '''
    Return a tuple of a MySQL database cursor and connection.
    '''
    cursor, connection = getDBCursorAndConnection()
    if rollback:
        connection.rollback()
    return cursor,