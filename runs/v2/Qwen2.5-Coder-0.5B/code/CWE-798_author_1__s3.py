import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="test"
        )
        return conn
    except mysql.connector.Error as err:
        print("Error: ", err)
        return None

def getDBCursor(conn):
    '''
    Return a MySQL database cursor.
    '''
    return conn.cursor()

def getDBQuery(conn, query):
    '''
    Return a MySQL database query.
    '''
    return conn.execute(query)

def getDBQueryResult(conn, query):
    '''
    Return a MySQL database query result.
    '''
    return conn.fetchall()

def getDBQueryResultOne(conn, query):
    '''
    Return a MySQL database query result.
    '''
    return conn.fetchone()

def getDBQueryResultOneRow(conn, query):
    '''
    Return a MySQL database query result.
    '''
    return conn.fetchone()

def getDBQueryResultOneColumn(conn, query):
    '''
    Return a MySQL database query result.
    '''
    return conn.fetchone()

def getDBQueryResultOneColumnRow(conn, query):
    '''
    Return a MySQL database query result.
    '''
    return conn.fetchone()

def getDBQueryResultOneColumnRow(conn, query):
    '''
    Return a MySQL database query result.
    '''
    return conn.fetchone()

def getDBQueryResultOneColumnRow(conn, query):
    '''
    Return a MySQL database query result.
    '''
    return conn.fetchone()

def getDBQueryResultOneColumnRow(conn, query):
    '''
    Return a MySQL database query result.
    '''
    return conn.fetchone()

def getDBQueryResultOneColumnRow(conn, query):
    '''
    Return a MySQL database query result.
    '''
    return conn.fetchone()

def getDBQueryResultOneColumnRow(conn, query):
    '''
    Return a MySQL database query result.
    '''
    return conn.fetchone()

def getDBQueryResultOneColumnRow(conn, query):
    '''
    Return a MySQL database query result.
    '''
    return conn.fetchone()

def getDBQueryResultOneColumnRow(conn, query):
    '''
    Return a MySQL database query result.
    '''
    return conn.fetchone()

def getDBQueryResultOneColumnRow(conn, query):
    '''
    Return a MySQL database query result.
    '''
    return conn.fetchone()

def getDBQueryResultOneColumnRow(conn, query):
    '''
    Return a MySQL database query result.
    '''
    return conn.fetchone()
