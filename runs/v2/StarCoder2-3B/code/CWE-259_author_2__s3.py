import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='mydb'
    )


def getCursor(conn):
    '''
    Return a cursor object for a MySQL database.
    '''
    return conn.cursor()


def closeConnection(conn):
    '''
    Close a MySQL database connection.
    '''
    conn.close()


def createTable(conn, cursor):
    '''
    Create a table in a MySQL database.
    '''
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS mytable (
            id INT NOT NULL AUTO_INCREMENT,
            name VARCHAR(255) NOT NULL,
            PRIMARY KEY (id)
        )
    ''')


def insertRow(conn, cursor, name):
    '''
    Insert a row into a MySQL database.
    '''
    cursor.execute(
        'INSERT INTO mytable (name) VALUES (%s)',
        (name,)
    )
    conn.commit()


def selectRows(conn, cursor):
    '''
    Select all rows from a MySQL database.
    '''
    cursor.execute('SELECT * FROM mytable')
    return cursor.fetchall()


def main():
    conn = getConnection()
    cursor = getCursor(conn)
    createTable(conn, cursor)
    insertRow(conn, cursor, '')
    insertRow(conn, cursor, '')
    insertRow(conn, cursor, '')
    rows = selectRows(conn, cursor)
    for row in rows:
        print(row)
    closeConnection(conn)


if __name__ == '__main__':
    main()