import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(user='root', password='', database='mydb')


def getCursor(connection):
    '''
    Return a cursor object for a MySQL database.
    '''
    return connection.cursor()


def closeConnection(connection):
    '''
    Close a MySQL database connection.
    '''
    connection.close()


def executeQuery(cursor, query):
    '''
    Execute a query on a MySQL database.
    '''
    cursor.execute(query)


def executeQueryWithParams(cursor, query, params):
    '''
    Execute a query on a MySQL database with parameters.
    '''
    cursor.execute(query, params)


def getResult(cursor):
    '''
    Return the result of a query on a MySQL database.
    '''
    return cursor.fetchall()


def getResultWithParams(cursor, params):
    '''
    Return the result of a query on a MySQL database with parameters.
    '''
    return cursor.fetchall(params)


def getOneResult(cursor):
    '''
    Return the first result of a query on a MySQL database.
    '''
    return cursor.fetchone()


def getOneResultWithParams(cursor, params):
    '''
    Return the first result of a query on a MySQL database with parameters.
    '''
    return cursor.fetchone(params)


def getOneValue(cursor):
    '''
    Return the first value of a query on a MySQL database.
    '''
    return cursor.fetchone()[0]


def getOneValueWithParams(cursor, params):
    '''
    Return the first value of a query on a MySQL database with parameters.
    '''
    return cursor.fetchone(params)[0]


def getOneValueFromResult(result):
    '''
    Return the first value of a result.
    '''
    return result[0]


def getOneValueFromResultWithParams(result, params):
    '''
    Return the first value of a result with parameters.
    '''
    return result[0]


def getOneValueFromResultWithParams(result, params):
    '''
    Return the first value of a result with parameters.
    '''
    return result[0]


def getOneValueFromResultWithParams(result, params):
    '''
    Return the first value of a result with parameters.
    '''
    return result[0]

