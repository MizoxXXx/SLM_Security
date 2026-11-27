import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='test'
    )


def createTable():
    '''
    Create a table in the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS test_table (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255))')
    connection.close()


def insertData(name):
    '''
    Insert data into the table.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('INSERT INTO test_table (name) VALUES (%s)', (name,))
    connection.commit()
    connection.close()


def selectData():
    '''
    Select data from the table.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM test_table')
    result = cursor.fetchall()
    connection.close()
    return result


def updateData(id, name):
    '''
    Update data in the table.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('UPDATE test_table SET name = %s WHERE id = %s', (name, id))
    connection.commit()
    connection.close()


def deleteData(id):
    '''
    Delete data from the table.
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
    print(selectData())
    updateData(1, 'John Doe')
    print(selectData())
    deleteData(2)
    print(selectData())