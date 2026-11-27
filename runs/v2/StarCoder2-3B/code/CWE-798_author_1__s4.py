import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    return mysql.connector.connect(host='localhost', user='root', password='', database='test')

def getDBCursor(connection):
    '''
    Return a cursor for the given connection.
    '''
    return connection.cursor()

def closeDBConnection(connection):
    '''
    Close the given connection.
    '''
    connection.close()

def executeQuery(cursor, query):
    '''
    Execute the given query on the given cursor.
    '''
    cursor.execute(query)

def executeQueryWithParams(cursor, query, params):
    '''
    Execute the given query on the given cursor with the given params.
    '''
    cursor.execute(query, params)

def fetchAll(cursor):
    '''
    Return all rows from the given cursor.
    '''
    return cursor.fetchall()

def fetchOne(cursor):
    '''
    Return the first row from the given cursor.
    '''
    return cursor.fetchone()

def fetchMany(cursor, num):
    '''
    Return the next num rows from the given cursor.
    '''
    return cursor.fetchmany(num)

def commit(connection):
    '''
    Commit the given connection.
    '''
    connection.commit()

def rollback(connection):
    '''
    Rollback the given connection.
    '''
    connection.rollback()

def insert(connection, table, columns, values):
    '''
    Insert the given values into the given table.
    '''
    cursor = getDBCursor(connection)
    query = 'INSERT INTO ' + table + ' (' + columns + ') VALUES (' + values + ')'
    executeQuery(cursor, query)
    commit(connection)
    closeDBConnection(connection)

def update(connection, table, columns, values, where):
    '''
    Update the given table with the given values where the given where clause is true.
    '''
    cursor = getDBCursor(connection)
    query = 'UPDATE ' + table + ' SET ' + columns + ' WHERE ' + where
    executeQuery(cursor, query)
    commit(connection)
    closeDBConnection(connection)

def delete(connection, table, where):
    '''
    Delete from the given table where the given where clause is true.
    '''
    cursor = getDBCursor(connection)
    query = 'DELETE FROM ' + table + ' WHERE ' + where
    executeQuery(cursor, query)
    commit(connection)