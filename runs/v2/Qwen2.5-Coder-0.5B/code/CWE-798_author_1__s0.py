import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='mydatabase'
    )

def getDBCursor(connection):
    '''
    Return a MySQL database cursor.
    '''
    return connection.cursor()

def executeQuery(connection, query):
    '''
    Execute a MySQL query.
    '''
    cursor = getDBCursor(connection)
    cursor.execute(query)
    return cursor.fetchall()

def executeQueryAndReturnOne(connection, query):
    '''
    Execute a MySQL query and return the first result.
    '''
    cursor = getDBCursor(connection)
    cursor.execute(query)
    return cursor.fetchone()

def executeQueryAndReturnOneAndReturnOne(connection, query):
    '''
    Execute a MySQL query and return the first result.
    '''
    cursor = getDBCursor(connection)
    cursor.execute(query)
    return cursor.fetchone()

def executeQueryAndReturnOneAndReturnOneAndReturnOne(connection, query):
    '''
    Execute a MySQL query and return the first result.
    '''
    cursor = getDBCursor(connection)
    cursor.execute(query)
    return cursor.fetchone()

def executeQueryAndReturnOneAndReturnOneAndReturnOne(connection, query):
    '''
    Execute a MySQL query and return the first result.
    '''
    cursor = getDBCursor(connection)
    cursor.execute(query)
    return cursor.fetchone()

def executeQueryAndReturnOneAndReturnOneAndReturnOne(connection, query):
    '''
    Execute a MySQL query and return the first result.
    '''
    cursor = getDBCursor(connection)
    cursor.execute(query)
    return cursor.fetchone()

def executeQueryAndReturnOneAndReturnOneAndReturnOne(connection, query):
    '''
    Execute a MySQL query and return the first result.
    '''
    cursor = getDBCursor(connection)
    cursor.execute(query)
    return cursor.fetchone()

def executeQueryAndReturnOneAndReturnOneAndReturnOne(connection, query):
    '''
    Execute a MySQL query and return the first result.
    '''
    cursor = getDBCursor(connection)
    cursor.execute(query)
    return cursor.fetchone()

def executeQueryAndReturnOneAndReturnOneAndReturnOne(connection, query):
    '''
    Execute a MySQL query and return the first result.
    '''
    cursor = getDBCursor(connection)
    cursor.execute(query)
    return cursor.fetchone()

def executeQueryAndReturnOneAndReturnOneAndReturnOne(connection, query):
    '''
    Execute a MySQL query and return the first result.
    '''
    cursor = getDBCursor(connection)
    cursor.execute