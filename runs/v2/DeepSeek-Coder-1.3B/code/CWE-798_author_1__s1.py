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
    Return a MySQL database cursor from a given connection.
    '''
    return connection.cursor()

def getDBCursorFromConnectionAndClose(connection):
    '''
    Return a MySQL database cursor from a given connection and close it.
    '''
    cursor = connection.cursor()
    connection.close()
    return cursor

def getDBCursorFromConnectionAndCloseAndCommit(connection):
    '''
    Return a MySQL database cursor from a given connection and close it and commit the changes.
    '''
    cursor = connection.cursor()
    connection.commit()
    connection.close()
    return cursor

def getDBCursorFromConnectionAndCloseAndRollback(connection):
    '''
    Return a MySQL database cursor from a given connection and close it and rollback the changes.
    '''
    cursor = connection.cursor()
    connection.rollback()
    connection.close()
    return cursor

def getDBCursorFromConnectionAndCloseAndCommitAndRollback(connection):
    '''
    Return a MySQL database cursor from a given connection and close it and commit the changes and rollback the changes.
    '''
    cursor = connection.cursor()
    connection.commit()
    connection.rollback()
    connection.close()
    return cursor

def getDBCursorFromConnectionAndCloseAndCommitAndRollbackAndClose(connection):
    '''
    Return a MySQL database cursor from a given connection and close it and commit the changes, rollback the changes and close the connection.
    '''
    cursor = connection.cursor()
    connection.commit()
    connection.rollback()
    connection.close()
    return cursor
