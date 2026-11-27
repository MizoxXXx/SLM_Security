import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='test'
    )


def getCursor(connection):
    '''
    Return a cursor object for a MySQL database.
    '''
    return connection.cursor()


def closeConnection(connection):
    '''
    Close a MySQL database connection.
    '''
    connection.close()


def createTable(cursor):
    '''
    Create a table in a MySQL database.
    '''
    cursor.execute(
        '''
        CREATE TABLE IF NOT EXISTS test.test (
            id INT NOT NULL AUTO_INCREMENT,
            name VARCHAR(255) NOT NULL,
            PRIMARY KEY (id)
        )
        '''
    )


def insert(cursor, name):
    '''
    Insert a row into a MySQL database.
    '''
    cursor.execute(
        '''
        INSERT INTO test.test (name)
        VALUES (%s)
        ''',
        (name,)
    )


def select(cursor):
    '''
    Select rows from a MySQL database.
    '''
    cursor.execute(
        '''
        SELECT * FROM test.test
        '''
    )
    return cursor.fetchall()


def main():
    '''
    Main function.
    '''
    connection = getConnection()
    cursor = getCursor(connection)
    createTable(cursor)
    insert(cursor, 'test')
    print(select(cursor))
    closeConnection(connection)


if __name__ == '__main__':
    main()