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
    Return a MySQL database cursor.
    '''
    return connection.cursor()

def closeDBCursor(cursor):
    '''
    Close a MySQL database cursor.
    '''
    cursor.close()

def closeDBConnection(connection):
    '''
    Close a MySQL database connection.
    '''
    connection.close()

def executeQuery(cursor, query):
    '''
    Execute a MySQL query.
    '''
    cursor.execute(query)

def getQueryResult(cursor, query):
    '''
    Get the result of a MySQL query.
    '''
    cursor.execute(query)
    return cursor.fetchall()

def getQueryResultOneRow(cursor, query):
    '''
    Get the result of a MySQL query as a single row.
    '''
    cursor.execute(query)
    return cursor.fetchone()

def getQueryResultOneColumn(cursor, query):
    '''
    Get the result of a MySQL query as a single column.
    '''
    cursor.execute(query)
    return [row[0] for row in cursor.fetchall()]

def getQueryResultOneRowOneColumn(cursor, query):
    '''
    Get the result of a MySQL query as a single row and single column.
    '''
    cursor.execute(query)
    return cursor.fetchone()[0]

def getQueryResultOneRowOneColumnOneRow(cursor, query):
    '''
    Get the result of a MySQL query as a single row and single column.
    '''
    cursor.execute(query)
    return cursor.fetchone()[0]

def getQueryResultOneRowOneColumnOneRowOneColumn(cursor, query):
    '''
    Get the result of a MySQL query as a single row and single column.
    '''
    cursor.execute(query)
    return cursor.fetchone()[0]

def getQueryResultOneRowOneColumnOneRowOneColumnOneRow(cursor, query):
    '''
    Get the result of a MySQL query as a single row and single column.
    '''
    cursor.execute(query)
    return cursor.fetchone()[0]

def getQueryResultOneRowOneColumnOneRowOneColumnOneRowOneColumn(cursor, query):
    '''
    Get the result of a MySQL query as a single row and single column.
    '''
    cursor.execute(query)
    return cursor.fetchone()[0]

def getQueryResultOneRowOneColumnOneRowOneColumnOneRowOneColumnOneRow(cursor, query):
    '''
    Get the result of a MySQL query as a single row and single column.
    '''
    cursor