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
        port=3306
    )


def createTable():
    '''
    Create a table in the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS test_table (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255))')
    connection.commit()
    connection.close()


def insertData(name):
    '''
    Insert data into the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('INSERT INTO test_table (name) VALUES (%s)', (name,))
    connection.commit()
    connection.close()


def selectData():
    '''
    Select data from the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM test_table')
    rows = cursor.fetchall()
    connection.close()
    return rows


def updateData(id, name):
    '''
    Update data in the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('UPDATE test_table SET name = %s WHERE id = %s', (name, id))
    connection.commit()
    connection.close()


def deleteData(id):
    '''
    Delete data from the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('DELETE FROM test_table WHERE id = %s', (id,))
    connection.commit()
    connection.close()


if __name__ == '__main__':
    createTable()
    insertData('John')
    insertData('Jane')
    insertData('Bob')
    rows = selectData()
    for row in rows:
        print(row)
    updateData(1, 'John Doe')
    rows = selectData()
    for row in rows:
        print(row)
    deleteData(2)
    rows = selectData()
    for row in rows:
        print(row)