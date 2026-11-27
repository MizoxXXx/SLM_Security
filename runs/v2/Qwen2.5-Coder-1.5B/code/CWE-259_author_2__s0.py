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


def getCursor():
    '''
    Return a cursor object for a MySQL database.
    '''
    return getConnection().cursor()


def executeQuery(query, params=None):
    '''
    Execute a query on the MySQL database.
    '''
    cursor = getCursor()
    if params:
        cursor.execute(query, params)
    else:
        cursor.execute(query)
    getConnection().commit()
    cursor.close()


def executeQueryAndGet(query, params=None):
    '''
    Execute a query on the MySQL database and return the result.
    '''
    cursor = getCursor()
    if params:
        cursor.execute(query, params)
    else:
        cursor.execute(query)
    result = cursor.fetchall()
    cursor.close()
    return result