import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='mydatabase'
    )


def createTable():
    '''
    Create a table in the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS mytable (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255))')
    connection.commit()
    cursor.close()
    connection.close()


def insertData():
    '''
    Insert a new row into the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('INSERT INTO mytable (name) VALUES (%s)', ('John Doe'))
    connection.commit()
    cursor.close()
    connection.close()


def selectData():
    '''
    Select all rows from the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM mytable')
    rows = cursor.fetchall()
    for row in rows:
        print(row)
    cursor.close()
    connection.close()


def updateData():
    '''
    Update a row in the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('UPDATE mytable SET name = %s WHERE id = %s', ('Jane Doe', 1))
    connection.commit()
    cursor.close()
    connection.close()


def deleteData():
    '''
    Delete a row from the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('DELETE FROM mytable WHERE id = %s', (1,))
    connection.commit()
    cursor.close()
    connection.close()


if __name__ == '__main__':
    createTable()
    insertData()
    selectData()
    updateData()
    deleteData()