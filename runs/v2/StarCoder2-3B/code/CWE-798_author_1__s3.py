import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    return mysql.connector.connect(host='localhost', user='root', password='', database='test')

def getDBCursor(connection):
    '''
    Return a MySQL database cursor.
    '''
    return connection.cursor()

def getDBRow(cursor, query):
    '''
    Return a single row from a MySQL database.
    '''
    cursor.execute(query)
    return cursor.fetchone()

def getDBRows(cursor, query):
    '''
    Return a list of rows from a MySQL database.
    '''
    cursor.execute(query)
    return cursor.fetchall()

def getDBColumn(cursor, query):
    '''
    Return a list of values from a MySQL database.
    '''
    cursor.execute(query)
    return [row[0] for row in cursor.fetchall()]

def getDBValue(cursor, query):
    '''
    Return a single value from a MySQL database.
    '''
    cursor.execute(query)
    return cursor.fetchone()[0]

def executeDBQuery(cursor, query):
    '''
    Execute a MySQL database query.
    '''
    cursor.execute(query)

def executeDBQueryMany(cursor, query, values):
    '''
    Execute a MySQL database query with multiple values.
    '''
    cursor.executemany(query, values)

def executeDBQueryManyParams(cursor, query, params):
    '''
    Execute a MySQL database query with multiple values.
    '''
    cursor.executemany(query, params)

def closeDBConnection(connection):
    '''
    Close a MySQL database connection.
    '''
    connection.close()

def closeDBCursor(cursor):
    '''
    Close a MySQL database cursor.
    '''
    cursor.close()