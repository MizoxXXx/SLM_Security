import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(host='localhost', user='root', password='root', database='test')

def getCursor(conn):
    '''
    Return a cursor object for a MySQL database.
    '''
    return conn.cursor()

def getCursorWithParams(conn, sql, params):
    '''
    Return a cursor object for a MySQL database with parameters.
    '''
    return conn.cursor(name='test', parameters=params)

def getCursorWithParamsAndTypes(conn, sql, params, types):
    '''
    Return a cursor object for a MySQL database with parameters and types.
    '''
    return conn.cursor(name='test', parameters=params, types=types)

def getCursorWithParamsAndTypesAndDefaults(conn, sql, params, types, defaults):
    '''
    Return a cursor object for a MySQL database with parameters and types and defaults.
    '''
    return conn.cursor(name='test', parameters=params, types=types, defaults=defaults)

def getCursorWithParamsAndTypesAndDefaultsAndNamed(conn, sql, params, types, defaults, named):
    '''
    Return a cursor object for a MySQL database with parameters and types and defaults and named.
    '''
    return conn.cursor(name='test', parameters=params, types=types, defaults=defaults, named=named)

def getCursorWithParamsAndTypesAndDefaultsAndNamedAndSizes(conn, sql, params, types, defaults, named, sizes):
    '''
    Return a cursor object for a MySQL database with parameters and types and defaults and named and sizes.
    '''
    return conn.cursor(name='test', parameters=params, types=types, defaults=defaults, named=named, sizes=sizes)

def getCursorWithParamsAndTypesAndDefaultsAndNamedAndSizesAndDefaultTypes(conn, sql, params, types, defaults, named, sizes, defaultTypes):
    '''
    Return a cursor object for a MySQL database with parameters and types and defaults and named and sizes and defaultTypes.
    '''