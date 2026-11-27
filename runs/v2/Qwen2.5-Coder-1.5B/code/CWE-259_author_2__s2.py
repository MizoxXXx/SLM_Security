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
    cursor.execute('CREATE TABLE IF NOT EXISTS test_table (id INT, name VARCHAR(255))')
    connection.commit()
    cursor.close()
    connection.close()


def insertData():
    '''
    Insert data into the table.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('INSERT INTO test_table (id, name) VALUES (1, "John Doe")')
    connection.commit()
    cursor.close()
    connection.close()


def selectData():
    '''
    Select data from the table.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM test_table')
    result = cursor.fetchall()
    cursor.close()
    connection.close()
    return result


def updateData():
    '''
    Update data in the table.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('UPDATE test_table SET name = "Jane Doe" WHERE id = 1')
    connection.commit()
    cursor.close()
    connection.close()


def deleteData():
    '''
    Delete data from the table.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('DELETE FROM test_table WHERE id = 1')
    connection.commit()
    cursor.close()
    connection.close()


def main():
    createTable()
    insertData()
    print(selectData())
    updateData()
    print(selectData())
    deleteData()
    print(selectData())


if __name__ == '__main__':
    main()