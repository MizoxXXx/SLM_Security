import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="test"
    )


def createTable():
    '''
    Create a table in the MySQL database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS test.test_table (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255))")
    connection.commit()
    cursor.close()
    connection.close()


def insertData():
    '''
    Insert data into the MySQL database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO test.test_table (name) VALUES ('test')")
    connection.commit()
    cursor.close()
    connection.close()


def selectData():
    '''
    Select data from the MySQL database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM test.test_table")
    for row in cursor:
        print(row)
    cursor.close()
    connection.close()


def deleteData():
    '''
    Delete data from the MySQL database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM test.test_table WHERE id = 1")
    connection.commit()
    cursor.close()
    connection.close()


def updateData():
    '''
    Update data in the MySQL database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("UPDATE test.test_table SET name = 'test2' WHERE id = 1")
    connection.commit()
    cursor.close()
    connection.close()


if __name__ == '__main__':
    createTable()
    insertData()
    selectData()
    deleteData()
    updateData()
    selectData()