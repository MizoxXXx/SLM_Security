import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="mydatabase"
    )
    return db

def getDBCursor(db):
    '''
    Return a MySQL database cursor.
    '''
    return db.cursor()

def getDBQuery(db, query):
    '''
    Return a MySQL database query.
    '''
    return db.cursor().execute(query)

def getDBResult(db, query):
    '''
    Return a MySQL database result.
    '''
    return db.cursor().fetchall()

def getDBCommit(db):
    '''
    Return a MySQL database commit.
    '''
    db.commit()

def getDBClose(db):
    '''
    Return a MySQL database close.
    '''
    db.close()