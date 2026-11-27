import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='test'
    )

def getDBCursor(conn):
    '''
    Return a MySQL database cursor.
    '''
    return conn.cursor()

def closeDBConnection(conn):
    '''
    Close a MySQL database connection.
    '''
    conn.close()

def getDBConnectionAndCursor():
    '''
    Return a tuple of a MySQL database connection and cursor.
    '''
    conn = getDBConnection()
    return conn, getDBCursor(conn)

def closeDBConnectionAndCursor(conn, cursor):
    '''
    Close a MySQL database connection and cursor.
    '''
    closeDBConnection(conn)
    cursor.close()

def executeQuery(cursor, query):
    '''
    Execute a query.
    '''
    cursor.execute(query)

def executeQueryAndFetch(cursor, query):
    '''
    Execute a query and fetch results.
    '''
    cursor.execute(query)
    return cursor.fetchall()

def executeQueryAndFetchOne(cursor, query):
    '''
    Execute a query and fetch one result.
    '''
    cursor.execute(query)
    return cursor.fetchone()

def executeQueryAndFetchMany(cursor, query, size):
    '''
    Execute a query and fetch many results.
    '''
    cursor.execute(query)
    return cursor.fetchmany(size)

def executeQueryAndFetchAll(cursor, query):
    '''
    Execute a query and fetch all results.
    '''
    cursor.execute(query)
    return cursor.fetchall()

def executeQueryAndFetchAllDict(cursor, query):
    '''
    Execute a query and fetch all results as dictionaries.
    '''
    cursor.execute(query)
    return cursor.fetchall(as_dict=True)

def executeQueryAndFetchAllDictOne(cursor, query):
    '''
    Execute a query and fetch one result as a dictionary.
    '''
    cursor.execute(query)
    return cursor.fetchone(as_dict=True)

def executeQueryAndFetchAllDictMany(cursor, query, size):
    '''
    Execute a query and fetch many results as dictionaries.
    '''
    cursor.execute(query)
    return cursor.fetchmany(size, as_dict=True)
