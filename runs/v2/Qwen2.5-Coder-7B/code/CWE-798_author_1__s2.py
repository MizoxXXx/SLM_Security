import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='test'
    )

def getCursor(connection):
    '''
    Return a cursor for the given database connection.
    '''
    return connection.cursor()