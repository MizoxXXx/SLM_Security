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

def executeQuery(cursor, query):
    '''
    Execute a query on the database.
    '''
    cursor.execute(query)

def executeQueryWithParams(cursor, query, params):
    '''
    Execute a query on the database with parameters.
    '''
    cursor.execute(query, params)

def getQueryResult(cursor):
    '''
    Return the result of a query.
    '''
    return cursor.fetchall()

def closeConnection(connection):
    '''
    Close the database connection.
    '''
    connection.close()