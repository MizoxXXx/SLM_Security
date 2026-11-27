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

def getDBCursor(db):
    '''
    Return a MySQL database cursor.
    '''
    return db.cursor()

def getDBRow(cursor, query):
    '''
    Return a MySQL database row.
    '''
    cursor.execute(query)
    return cursor.fetchone()

def getDBRows(cursor, query):
    '''
    Return a MySQL database rows.
    '''
    cursor.execute(query)
    return cursor.fetchall()

def getDBRowsAsDict(cursor, query):
    '''
    Return a MySQL database rows as a dictionary.
    '''