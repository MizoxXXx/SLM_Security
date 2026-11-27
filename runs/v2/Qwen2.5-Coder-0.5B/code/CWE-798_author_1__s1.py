import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="mydb"
    )

def getDBCursor(dbConnection):
    '''
    Return a MySQL database cursor.
    '''
    return dbConnection.cursor()

def getDBQuery(dbConnection, query):
    '''
    Return a MySQL database query.
    '''
    dbCursor = getDBCursor(dbConnection)
    dbCursor.execute(query)
    return dbCursor.fetchall()

def getDBQueryOne(dbConnection, query):
    '''
    Return a MySQL database query.
    '''
    dbCursor = getDBCursor(dbConnection)
    dbCursor.execute(query)
    return dbCursor.fetchone()