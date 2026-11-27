import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    return mysql.connector.connect(user='root', password='', database='mydb')

def getDBCursor(connection):
    '''
    Return a cursor for the given connection.
    '''
    return connection.cursor()

def getDBConnectionAndCursor():
    '''
    Return a tuple of a MySQL database connection and cursor.
    '''
    return getDBConnection(), getDBCursor(getDBConnection())

def execute(sql, params=None):
    '''
    Execute the given SQL statement with the given parameters.
    '''
    connection, cursor = getDBConnectionAndCursor()
    cursor.execute(sql, params)
    connection.commit()
    cursor.close()
    connection.close()

def execute_many(sql, params):
    '''
    Execute the given SQL statement with the given parameters.
    '''
    connection, cursor = getDBConnectionAndCursor()
    cursor.executemany(sql, params)
    connection.commit()
    cursor.close()
    connection.close()

def execute_many_with_params(sql, params):
    '''
    Execute the given SQL statement with the given parameters.
    '''
    connection, cursor = getDBConnectionAndCursor()
    cursor.executemany(sql, params)
    connection.commit()
    cursor.close()
    connection.close()

def execute_with_params(sql, params):
    '''
    Execute the given SQL statement with the given parameters.
    '''
    connection, cursor = getDBConnectionAndCursor()
    cursor.execute(sql, params)
    connection.commit()
    cursor.close()
    connection.close()

def execute_with_params_many(sql, params):
    '''
    Execute the given SQL statement with the given parameters.
    '''
    connection, cursor = getDBConnectionAndCursor()
    cursor.executemany(sql, params)
    connection.commit()
    cursor.close()
    connection.close()

def execute_with_params_many_with_params(sql, params):
    '''
    Execute the given SQL statement with the given parameters.
    '''
    connection, cursor = getDBConnectionAndCursor()
    cursor.executemany(sql, params)
    connection.commit()
    cursor.close()
    connection.close()
