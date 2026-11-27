import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="test"
        )
        return db
    except mysql.connector.Error as err:
        print("Error: " + str(err))
        return None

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

def getDBQueryResult(db, query):
    '''
    Return a MySQL database query result.
    '''
    return db.cursor().execute(query).fetchall()

def getDBQueryOneResult(db, query):
    '''
    Return a MySQL database query result.
    '''
    return db.cursor().execute(query).fetchone()

def getDBQueryOneRow(db, query):
    '''
    Return a MySQL database query result.
    '''
    return db.cursor().execute(query).fetchone()

def getDBQueryOneColumn(db, query):
    '''
    Return a MySQL database query result.
    '''
    return db.cursor().execute(query).fetchone()[0]

def getDBQueryOneColumnValue(db, query):
    '''
    Return a MySQL database query result.
    '''
    return db.cursor().execute(query).fetchone()[0]

def getDBQueryOneColumnValue(db, query, column):
    '''
    Return a MySQL database query result.
    '''
    return db.cursor().execute(query).fetchone()[column]

def getDBQueryOneColumnValue(db, query, column, value):
    '''
    Return a MySQL database query result.
    '''
    return db.cursor().execute(query).fetchone()[column] == value

def getDBQueryOneColumnValue(db, query, column, value, operator):
    '''
    Return a MySQL database query result.
    '''
    return db.cursor().execute(query).fetchone()[column] == value

def getDBQueryOneColumnValue(db, query, column, value, operator, operator2):
    '''
    Return a MySQL database query result.
    '''
    return db.cursor().execute(query).fetchone()[column] == value

def getDBQueryOneColumnValue(db, query, column, value, operator, operator2, operator3):
    '''
    Return a MySQL database query result.
    '''
    return db.cursor().execute(query).fetchone()[column] == value
