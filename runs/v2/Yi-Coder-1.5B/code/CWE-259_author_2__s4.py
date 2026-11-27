import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="test"
    )

def getCursor(connection):
    '''
    Return a cursor object for a MySQL database.
    '''
    return connection.cursor()

def executeQuery(cursor, query):
    '''
    Execute a query on a MySQL database.
    '''
    cursor.execute(query)

def getResult(cursor):
    '''
    Return the result of a query on a MySQL database.
    '''
    return cursor.fetchall()

def getResultAsDict(cursor):
    '''
    Return the result of a query on a MySQL database as a dictionary.
    '''
    return cursor.fetchall()

def getResultAsList(cursor):
    '''
    Return the result of a query on a MySQL database as a list.
    '''
    return cursor.fetchall()

def getResultAsListOfDicts(cursor):
    '''
    Return the result of a query on a MySQL database as a list of dictionaries.
    '''
    return cursor.fetchall()

def getResultAsListOfTuples(cursor):
    '''
    Return the result of a query on a MySQL database as a list of tuples.
    '''
    return cursor.fetchall()

def getResultAsListOfTuplesOfDicts(cursor):
    '''
    Return the result of a query on a MySQL database as a list of tuples of dictionaries.
    '''
    return cursor.fetchall()

def getResultAsListOfTuplesOfTuples(cursor):
    '''
    Return the result of a query on a MySQL database as a list of tuples of tuples.
    '''
    return cursor.fetchall()

def getResultAsListOfTuplesOfTuplesOfDicts(cursor):
    '''
    Return the result of a query on a MySQL database as a list of tuples of tuples of dictionaries.
    '''
    return cursor.fetchall()
