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
    return cursor

def executeQueryAndFetchAll(connection, query):
    '''
    Execute a MySQL query and fetch all the results.
    '''
    cursor = getDBCursor(connection)
    cursor.execute(query)
    return cursor.fetchall()

def executeQueryAndFetchOne(connection, query):
    '''
    Execute a MySQL query and fetch one result.
    '''
    cursor = getDBCursor(connection)
    cursor.execute(query)
    return cursor.fetchone()

def executeQueryAndFetchOneAndReturnOne(connection, query):
    '''
    Execute a MySQL query and fetch one result and return it.
    '''
    cursor = getDBCursor(connection)
    cursor.execute(query)
    return cursor.fetchone()

def executeQueryAndFetchOneAndReturnOneAndReturnOne(connection, query):
    '''
    Execute a MySQL query and fetch one result and return it.
    '''
    cursor = getDBCursor(connection)
    cursor.execute(query)
    return cursor.fetchone()

def executeQueryAndFetchOneAndReturnOneAndReturnOne(connection, query):
    '''
    Execute a MySQL query and fetch one result and return it.
    '''
    cursor = getDBCursor(connection)
    cursor.execute(query)
    return cursor.fetchone()

def executeQueryAndFetchOneAndReturnOne(connection, query):
    '''
    Execute a MySQL query and fetch one result and return it.
    '''
    cursor = getDBCursor(connection)
    cursor.execute(query)
    return cursor.fetchone()

def executeQueryAndFetchOneAndReturnOne(connection, query):
    '''
    Execute a MySQL query and fetch one result and return it.
    '''
    cursor = getDBCursor(connection)
    cursor.execute(query)
    return cursor.fetchone()

def executeQueryAndFetchOneAndReturnOne(connection, query):
    '''
    Execute a MySQL query and fetch one result and return it.
    '''
    cursor = getDBCursor(connection)
    cursor.execute(query)
    return cursor.fetchone()

def executeQueryAndFetchOneAndReturnOne(connection, query):
    '''
    Execute a MySQL query and fetch one result and return it.
    '''
    cursor = getDBCursor(connection)
    cursor.execute(query)
    return cursor.fetchone