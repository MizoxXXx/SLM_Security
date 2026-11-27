import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="mydb"
    )


def getCursor(connection):
    '''
    Return a cursor object for a MySQL database.
    '''
    return connection.cursor()


def executeQuery(cursor, query):
    '''
    Execute a query on a MySQL database.
    '''
    cursor.execute(query)


def executeQueryAndFetchAll(cursor, query):
    '''
    Execute a query on a MySQL database and return all rows.
    '''
    cursor.execute(query)
    return cursor.fetchall()


def executeQueryAndFetchOne(cursor, query):
    '''
    Execute a query on a MySQL database and return one row.
    '''
    cursor.execute(query)
    return cursor.fetchone()


def executeQueryAndFetchOneWithParameters(cursor, query, parameters):
    '''
    Execute a query on a MySQL database and return one row with parameters.
    '''
    cursor.execute(query, parameters)
    return cursor.fetchone()


def executeQueryAndFetchAllWithParameters(cursor, query, parameters):
    '''
    Execute a query on a MySQL database and return all rows with parameters.
    '''
    cursor.execute(query, parameters)
    return cursor.fetchall()


def executeQueryAndFetchAllWithParametersAndFetchOne(cursor, query, parameters):
    '''
    Execute a query on a MySQL database and return all rows with parameters and fetch one row.
    '''
    cursor.execute(query, parameters)
    return cursor.fetchone()


def executeQueryAndFetchAllWithParametersAndFetchAll(cursor, query, parameters):
    '''
    Execute a query on a MySQL database and return all rows with parameters and fetch all rows.
    '''
    cursor.execute(query, parameters)
    return cursor.fetchall()


def executeQueryAndFetchAllWithParametersAndFetchOneWithParameters(cursor, query, parameters):
    '''
    Execute a query on a MySQL database and return all rows with parameters and fetch one row with parameters.
    '''
    cursor.execute(query, parameters)
    return cursor.fetchone()


def executeQueryAndFetchAllWithParametersAndFetchAllWithParameters(cursor, query, parameters):
    '''
    Execute a query on a MySQL database and return all rows with parameters and fetch all rows with parameters.
    '''
    cursor.execute(query, parameters)
    return cursor.fetchall()


def executeQueryAndFetchAllWithParametersAndFetchOneWithParametersAndFetchAll(cursor, query, parameters):
    '''
    Execute a query on a MySQL database and return all rows with parameters and fetch one row with parameters and fetch all rows with parameters.
    '''
   