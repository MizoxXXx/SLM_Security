import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
    '''
    return mysql.connector.connect(host='localhost', user='root', password='root', database='test')

def getDBConnectionWithUser(user):
    '''
    Return a MySQL database connection with the given user.
    '''
    return mysql.connector.connect(host='localhost', user=user, password='root', database='test')

def getDBConnectionWithUserAndPassword(user, password):
    '''
    Return a MySQL database connection with the given user and password.
    '''
    return mysql.connector.connect(host='localhost', user=user, password=password, database='test')

def getDBConnectionWithUserAndPasswordAndDatabase(user, password, database):
    '''
    Return a MySQL database connection with the given user and password and database.
    '''
    return mysql.connector.connect(host='localhost', user=user, password=password, database=database)

def getDBConnectionWithUserAndPasswordAndDatabaseAndHost(user, password, database, host):
    '''
    Return a MySQL database connection with the given user and password and database and host.
    '''
    return mysql.connector.connect(host=host, user=user, password=password, database=database)

def getDBConnectionWithUserAndPasswordAndDatabaseAndHostAndPort(user, password, database, host, port):
    '''
    Return a MySQL database connection with the given user and password and database and host and port.
    '''
    return mysql.connector.connect(host=host, port=port, user=user, password=password, database=database)

def getDBConnectionWithUserAndPasswordAndDatabaseAndHostAndPortAndUnixSocket(user, password, database, host, port, unix_socket):
    '''
    Return a MySQL database connection with the given user and password and database and host and port and unix_socket.
    '''
    return mysql.connector.connect(host=host, port=port, unix_socket=unix_socket, user=user, password=password, database=database)
