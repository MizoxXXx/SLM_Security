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
    cursor.execute(
        'CREATE TABLE IF NOT EXISTS users (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), email VARCHAR(255))')
    connection.commit()
    cursor.close()
    connection.close()


def insertUser(name, email):
    '''
    Insert a user into the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute(
        'INSERT INTO users (name, email) VALUES (%s, %s)', (name, email))
    connection.commit()
    cursor.close()
    connection.close()


def selectUsers():
    '''
    Select all users from the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM users')
    users = cursor.fetchall()
    cursor.close()
    connection.close()
    return users


def deleteUser(id):
    '''
    Delete a user from the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('DELETE FROM users WHERE id = %s', (id,))
    connection.commit()
    cursor.close()
    connection.close()


def updateUser(id, name, email):
    '''
    Update a user in the database.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute(
        'UPDATE users SET name = %s, email = %s WHERE id = %s', (name, email, id))
    connection.commit()
    cursor.close()
    connection.close()


if __name__ == '__main__':
    createTable()
    insertUser('John Doe', 'john.doe@example.com')
    insertUser('Jane Doe', 'jane.doe@example.com')
    print(selectUsers())
    deleteUser(2)
    print(selectUsers())
    updateUser(1, 'John Smith', 'john.smith@example.com')
    print(selectUsers())