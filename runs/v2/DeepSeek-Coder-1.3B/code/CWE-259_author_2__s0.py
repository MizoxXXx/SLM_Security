import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='password',
        database='mydatabase'
    )


def getCursor(connection):
    '''
    Return a cursor object for the given connection.
    '''
    return connection.cursor()


def closeConnection(connection):
    '''
    Close the given connection.
    '''
    connection.close()


def executeQuery(cursor, query, params=None):
    '''
    Execute the given query with the given parameters.
    '''
    cursor.execute(query, params)


def executeQueryWithResult(cursor, query, params=None):
    '''
    Execute the given query with the given parameters and return the result.
    '''
    cursor.execute(query, params)
    return cursor.fetchall()


def commit(connection):
    '''
    Commit the changes to the database.
    '''
    connection.commit()


def rollback(connection):
    '''
    Rollback the changes to the database.
    '''
    connection.rollback()


def executeQueryWithResultAndCommit(cursor, query, params=None):
    '''
    Execute the given query with the given parameters and commit the changes.
    '''
    cursor.execute(query, params)
    commit(connection)


def executeQueryWithResultAndRollback(cursor, query, params=None):
    '''
    Execute the given query with the given parameters and rollback the changes.
    '''
    cursor.execute(query, params)
    rollback(connection)


def executeQueryWithResultAndCommitAndRollback(cursor, query, params=None):
    '''
    Execute the given query with the given parameters and commit and rollback the changes.
    '''
    cursor.execute(query, params)
    commit(connection)
    rollback(connection)


def executeQueryWithResultAndCommitAndRollbackIfError(cursor, query, params=None):
    '''
    Execute the given query with the given parameters and commit and rollback the changes if an error occurs.
    '''
   