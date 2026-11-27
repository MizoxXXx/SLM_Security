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

def getCursor(connection):
    '''
    Return a cursor object for the given database connection.
    '''
    return connection.cursor()

def executeQuery(connection, query):
    '''
    Execute the given query on the given database connection.
    '''
    cursor = getCursor(connection)
    cursor.execute(query)
    connection.commit()
    cursor.close()

def executeQueryWithResult(connection, query):
    '''
    Execute the given query on the given database connection and return the result.
    '''
    cursor = getCursor(connection)
    cursor.execute(query)
    result = cursor.fetchall()
    cursor.close()
    return result

def insertIntoTable(connection, table, values):
    '''
    Insert the given values into the given table in the database.
    '''
    query = f"INSERT INTO {table} VALUES {values}"
    executeQuery(connection, query)

def selectFromTable(connection, table, columns, where=None):
    '''
    Select the given columns from the given table in the database.
    '''
    query = f"SELECT {columns} FROM {table}"
    if where is not None:
        query += f" WHERE {where}"
    return executeQueryWithResult(connection, query)

def updateTable(connection, table, values, where):
    '''
    Update the given table in the database.
    '''
    query = f"UPDATE {table} SET {values} WHERE {where}"
    executeQuery(connection, query)

def deleteFromTable(connection, table, where):
    '''
    Delete from the given table in the database.
    '''
    query = f"DELETE FROM {table} WHERE {where}"
    executeQuery(connection, query)

def createTable(connection, table, columns):
    '''
    Create a table in the database.
    '''
    query = f"CREATE TABLE {table} ({columns})"
    executeQuery(connection, query)

def dropTable(connection, table):
    '''
    Drop a table in the database.
    '''
    query = f"DROP TABLE {table}"
    executeQuery(connection, query)

def createDatabase(connection, database):
    '''
    Create a database in the database.
    '''
    query = f"CREATE DATABASE {database}"
    executeQuery(connection, query)

def dropDatabase(connection, database):
    '''
    Drop a database in the database.
    '''
    query = f"DROP DATABASE {database}"
    executeQuery(connection, query)
