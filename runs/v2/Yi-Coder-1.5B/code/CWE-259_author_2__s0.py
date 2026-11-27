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

def getResultAsList(cursor):
    '''
    Return the result of a query on a MySQL database as a list.
    '''
    return [row[0] for row in cursor.fetchall()]

def getResultAsDict(cursor):
    '''
    Return the result of a query on a MySQL database as a dictionary.
    '''
    return {row[0]: row[1] for row in cursor.fetchall()}

def getResultAsTuple(cursor):
    '''
    Return the result of a query on a MySQL database as a tuple.
    '''
    return tuple(cursor.fetchall())

def getResultAsSet(cursor):
    '''
    Return the result of a query on a MySQL database as a set.
    '''
    return set(cursor.fetchall())

def getResultAsDictWithKeys(cursor, keys):
    '''
    Return the result of a query on a MySQL database as a dictionary.
    '''
    return {row[0]: row[1] for row in cursor.fetchall() if row[0] in keys}

def getResultAsDictWithKeysAsTuple(cursor, keys):
    '''
    Return the result of a query on a MySQL database as a dictionary.
    '''
    return {row[0]: row[1] for row in cursor.fetchall() if row[0] in keys}

def getResultAsDictWithKeysAsList(cursor, keys):
    '''
    Return the result of a query on a MySQL database as a dictionary.
    '''