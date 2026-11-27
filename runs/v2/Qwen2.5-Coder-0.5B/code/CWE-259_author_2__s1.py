import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="mydb"
    )


def createTable():
    '''
    Create a table in the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), email VARCHAR(255))")
    connection.commit()
    cursor.close()
    connection.close()


def insertData():
    '''
    Insert data into the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO users (name, email) VALUES (%s, %s)", ("John Doe", "john.doe@example.com"))
    connection.commit()
    cursor.close()
    connection.close()


def selectData():
    '''
    Select data from the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()
    for row in rows:
        print(row)
    cursor.close()
    connection.close()


def updateData():
    '''
    Update data in the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("UPDATE users SET name = %s WHERE id = %s", ("Jane Doe", 1))
    connection.commit()
    cursor.close()
    connection.close()


def deleteData():
    '''
    Delete data from the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM users WHERE id = %s", (1,))
    connection.commit()
    cursor.close()
    connection.close()


def main():
    createTable()
    insertData()
    selectData()
    updateData()
    deleteData()


if __name__ == "__main__":
    main()