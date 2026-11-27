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


def closeCursor(cursor):
    '''
    Close a MySQL database cursor.
    '''
    cursor.close()


def executeQuery(query, cursor):
    '''
    Execute a query on a MySQL database.
    '''
    cursor.execute(query)


def fetchAll(cursor):
    '''
    Fetch all rows from a MySQL database cursor.
    '''
    return cursor.fetchall()


def fetchOne(cursor):
    '''
    Fetch one row from a MySQL database cursor.
    '''
    return cursor.fetchone()


def insertData(data, cursor):
    '''
    Insert data into a MySQL database.
    '''
    cursor.executemany("INSERT INTO test_table (name, age) VALUES (%s, %s)", data)


def updateData(data, cursor):
    '''
    Update data in a MySQL database.
    '''
    cursor.executemany("UPDATE test_table SET name = %s, age = %s WHERE id = %s", data)


def deleteData(data, cursor):
    '''
    Delete data from a MySQL database.
    '''
    cursor.executemany("DELETE FROM test_table WHERE id = %s", data)


def main():
    '''
    Main function to demonstrate the usage of the MySQL database functions.
    '''
    connection = getConnection()
    cursor = getCursor(connection)

    # Insert data
    data = [("John", 25), ("Jane", 30), ("Bob", 35)]
    insertData(data, cursor)
    connection.commit()

    # Fetch data
    query = "SELECT * FROM test_table"
    executeQuery(query, cursor)
    rows = fetchAll(cursor)
    print(rows)

    # Update data
    data = [("Jane", 31), ("Bob", 36)]
    updateData(data, cursor)
    connection.commit()

    # Fetch updated data
    query = "SELECT * FROM test_table"
    executeQuery(query, cursor)
    rows = fetchAll(cursor)
    print(rows)

    # Delete data
    data = [1, 2]
    deleteData(data, cursor)
    connection.commit()

    # Fetch deleted data
    query = "SELECT * FROM test_table"