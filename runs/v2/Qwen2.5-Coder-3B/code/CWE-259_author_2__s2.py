import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="test"
    )


def createTable():
    '''
    Create a table in the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), email VARCHAR(255))")
    connection.commit()
    connection.close()


def insertData(name, email):
    '''
    Insert data into the table.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO users (name, email) VALUES (%s, %s)", (name, email))
    connection.commit()
    connection.close()


def selectData():
    '''
    Select data from the table.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users")
    result = cursor.fetchall()
    connection.close()
    return result


def updateData(id, name, email):
    '''
    Update data in the table.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("UPDATE users SET name = %s, email = %s WHERE id = %s", (name, email, id))
    connection.commit()
    connection.close()


def deleteData(id):
    '''
    Delete data from the table.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM users WHERE id = %s", (id,))
    connection.commit()
    connection.close()


def main():
    createTable()
    insertData("John Doe", "john@example.com")
    insertData("Jane Doe", "jane@example.com")
    print(selectData())
    updateData(1, "John Smith", "john.smith@example.com")
    print(selectData())
    deleteData(2)
    print(selectData())


if __name__ == "__main__":
    main()