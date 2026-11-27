import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='test'
    )


def getCursor(connection):
    '''
    Return a cursor object for a MySQL database.
    '''
    return connection.cursor()


def getConnectionAndCursor():
    '''
    Return a connection and cursor object for a MySQL database.
    '''
    connection = getConnection()
    cursor = getCursor(connection)
    return connection, cursor


def closeConnection(connection):
    '''
    Close a MySQL database connection.
    '''
    connection.close()


def closeCursor(cursor):
    '''
    Close a MySQL database cursor.
    '''
    cursor.close()


def executeQuery(cursor, query, parameters=None):
    '''
    Execute a MySQL query and return the result.
    '''
    cursor.execute(query, parameters)
    return cursor.fetchall()


def executeQueryAndClose(cursor, query, parameters=None):
    '''
    Execute a MySQL query and close the cursor.
    '''
    cursor.execute(query, parameters)
    cursor.close()


def executeQueryAndCloseConnection(connection, query, parameters=None):
    '''
    Execute a MySQL query and close the connection.
    '''
    cursor = getCursor(connection)
    cursor.execute(query, parameters)
    cursor.close()
    connection.close()


def executeQueryAndCloseCursor(cursor, query, parameters=None):
    '''
    Execute a MySQL query and close the cursor.
    '''
    cursor.execute(query, parameters)
    cursor.close()


def executeQueryAndCloseConnectionAndCursor(connection, query, parameters=None):
    '''
    Execute a MySQL query and close the connection and cursor.
    '''
    cursor = getCursor(connection)
    cursor.execute(query, parameters)
    cursor.close()
    connection.close()

