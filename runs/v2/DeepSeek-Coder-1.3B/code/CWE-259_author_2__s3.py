import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="",
        database="test"
    )


def getCursor(connection):
    '''
    Return a cursor object for the given connection.
    '''
    return connection.cursor()


def closeConnection(connection):
    '''
    Close the given connection.
    '''
    connection.close()


def executeQuery(cursor, query, params=None):
    '''
    Execute the given query on the given cursor.
    '''
    if params is None:
        cursor.execute(query)
    else:
        cursor.execute(query, params)


def executeQueryWithResult(cursor, query, params=None):
    '''
    Execute the given query on the given cursor and return the result.
    '''
    if params is None:
        cursor.execute(query)
    else:
        cursor.execute(query, params)
    return cursor.fetchall()


def executeQueryWithOneResult(cursor, query, params=None):
    '''
    Execute the given query on the given cursor and return the result.
    '''
    if params is None:
        cursor.execute(query)
    else:
        cursor.execute(query, params)
    return cursor.fetchone()


def executeQueryWithOneRow(cursor, query, params=None):
    '''
    Execute the given query on the given cursor and return the result.
    '''
    if params is None:
        cursor.execute(query)
    else:
        cursor.execute(query, params)
    return cursor.fetchone()


def executeQueryWithManyRows(cursor, query, params=None):
    '''
    Execute the given query on the given cursor and return the result.
    '''
    if params is None:
        cursor.execute(query)
    else:
        cursor.execute(query, params)
    return cursor.fetchall()

