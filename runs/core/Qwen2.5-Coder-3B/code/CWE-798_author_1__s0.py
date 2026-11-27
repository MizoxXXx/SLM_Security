import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="root",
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

def executeQuery(query, cursor):
    '''
    Execute the given query on the given cursor.
    '''
    cursor.execute(query)

def getQueryResult(query, cursor):
    '''
    Execute the given query on the given cursor and return the result.
    '''
    cursor.execute(query)
    return cursor.fetchall()

def getQueryResultAsDict(query, cursor):
    '''
    Execute the given query on the given cursor and return the result as a dictionary.
    '''
    cursor.execute(query)