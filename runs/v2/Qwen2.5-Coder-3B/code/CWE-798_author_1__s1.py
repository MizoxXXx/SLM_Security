import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="mydb"
    )

def getDBCursor(connection):
    '''
    Return a cursor for the given connection.
    '''
    return connection.cursor()

def closeDBCursor(cursor):
    '''
    Close the given cursor.
    '''
    cursor.close()

def closeDBConnection(connection):
    '''
    Close the given connection.
    '''
    connection.close()

def executeQuery(cursor, query, params=None):
    '''
    Execute the given query with the given parameters.
    '''
    if params is None:
        cursor.execute(query)
    else:
        cursor.execute(query, params)

def fetchAll(cursor):
    '''
    Fetch all rows from the given cursor.
    '''
    return cursor.fetchall()

def fetchOne(cursor):
    '''
    Fetch one row from the given cursor.
    '''
    return cursor.fetchone()