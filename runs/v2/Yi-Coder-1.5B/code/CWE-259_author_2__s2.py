import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(host='localhost', user='root', password='root', database='test')

def getCursor(connection):
    '''
    Return a cursor object for a MySQL database.
    '''
    return connection.cursor()

def getCursorWithQuery(connection, query):
    '''
    Return a cursor object for a MySQL database with a query.
    '''
    return connection.cursor(buffered=True, prepared=True, dictionary=True)

def getCursorWithQueryAndArgs(connection, query, args):
    '''
    Return a cursor object for a MySQL database with a query and arguments.
    '''
    return connection.cursor(buffered=True, prepared=True, dictionary=True,
                             args=args)

def getCursorWithQueryAndArgsAndResults(connection, query, args, results):
    '''
    Return a cursor object for a MySQL database with a query and arguments and results.
    '''
    return connection.cursor(buffered=True, prepared=True, dictionary=True,
                             args=args, results=results)

def getCursorWithQueryAndArgsAndResultsAndRows(connection, query, args, results, rows):
    '''
    Return a cursor object for a MySQL database with a query and arguments and results and rows.
    '''
    return connection.cursor(buffered=True, prepared=True, dictionary=True,
                             args=args, results=results, rows=rows)

def getCursorWithQueryAndArgsAndResultsAndRowsAndColumns(connection, query, args, results, rows, columns):
    '''
    Return a cursor object for a MySQL database with a query and arguments and results and rows and columns.
    '''
    return connection.cursor(buffered=True, prepared=True, dictionary=True,
                             args=args, results=results, rows=rows, columns=columns)

def getCursorWithQueryAndArgsAndResultsAndRowsAndColumnsAndRows(connection, query, args, results, rows, columns, rows):
    '''
    Return a cursor object for a MySQL database with a query and arguments and results and rows and columns and rows.
    '''