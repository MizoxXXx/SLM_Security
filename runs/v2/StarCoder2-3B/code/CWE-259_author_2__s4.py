import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(host='localhost',
                                   user='root',
                                   password='',
                                   database='test')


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


def executeMany(cursor, query, values):
    '''
    Execute a query on a MySQL database.
    '''
    cursor.executemany(query, values)


def fetchOne(cursor):
    '''
    Fetch one row from a MySQL database.
    '''
    return cursor.fetchone()


def fetchAll(cursor):
    '''
    Fetch all rows from a MySQL database.
    '''
    return cursor.fetchall()


def fetchMany(cursor, size):
    '''
    Fetch a number of rows from a MySQL database.
    '''
    return cursor.fetchmany(size)


def commit(connection):
    '''
    Commit a MySQL database transaction.
    '''
    connection.commit()


def rollback(connection):
    '''
    Rollback a MySQL database transaction.
    '''
    connection.rollback()


def insert(connection, table, values):
    '''
    Insert a row into a MySQL database.
    '''
    cursor = getCursor(connection)
    query = 'INSERT INTO %s VALUES (%s)' % (table, ','.join(['%s'] * len(values)))
    executeQuery(cursor, query)
    commit(connection)
    closeConnection(connection)


def insertMany(connection, table, values):
    '''
    Insert multiple rows into a MySQL database.
    '''
    cursor = getCursor(connection)
    query = 'INSERT INTO %s VALUES (%s)' % (table, ','.join(['%s'] * len(values[0])))
    executeMany(cursor, query, values)
    commit(connection)
    closeConnection(connection)


def update(connection, table, values, where):
    '''
    Update a row in a MySQL database.
    '''
    cursor = getCursor(connection)