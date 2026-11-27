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
    Return a MySQL database cursor from a given database connection.
    '''
    return connection.cursor()

def getDBCursorFromConnectionWithAutoCommit(connection):
    '''
    Return a MySQL database cursor from a given database connection.
    '''
    return connection.cursor(buffered=True)

def getDBCursorFromConnectionWithAutoCommitAndDictResult(connection):
    '''
    Return a MySQL database cursor from a given database connection.
    '''
    return connection.cursor(buffered=True, dictionary=True)

def getDBCursorFromConnectionWithAutoCommitAndDictResultWithNamedPlaceholders(connection):
    '''
    Return a MySQL database cursor from a given database connection.
    '''
    return connection.cursor(buffered=True, dictionary=True, named_tuple=True)

def getDBCursorFromConnectionWithAutoCommitAndDictResultWithNamedPlaceholdersAndNamedPlaceholders(connection):
    '''
    Return a MySQL database cursor from a given database connection.
    '''
    return connection.cursor(buffered=True, dictionary=True, named_tuple=True, named_tuple_with_placeholders=True)

def getDBCursorFromConnectionWithAutoCommitAndDictResultWithNamedPlaceholdersAndNamedPlaceholdersAndNamedPlaceholders(connection):
    '''
    Return a MySQL database cursor from a given database connection.
    '''
    return connection.cursor(buffered=True, dictionary=True, named_tuple=True, named_tuple_with_placeholders=True, named_tuple_with_placeholders_with_placeholders=True)

def getDBCursorFromConnectionWithAutoCommitAndDictResultWithNamedPlaceholdersAndNamedPlaceholdersAndNamedPlaceholdersAndNamedPlaceholders(connection):
    '''
    Return a MySQL database cursor from a given database connection.
    '''
    return