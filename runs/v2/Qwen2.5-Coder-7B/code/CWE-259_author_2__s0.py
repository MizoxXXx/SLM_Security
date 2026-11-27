import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='test',
        auth_plugin='mysql_native_password'
    )


def getCursor(connection):
    '''
    Return a cursor object for a MySQL database.
    '''
    return connection.cursor()


def closeConnection(connection):
    '''
    Close a connection to a MySQL database.
    '''
    connection.close()