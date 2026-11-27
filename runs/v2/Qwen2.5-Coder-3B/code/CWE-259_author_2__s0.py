import mysql.connector


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='mydb'
    )


def createTable():
    '''
    Create a table named 'users' with columns 'id', 'name', and 'email'.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255),
            email VARCHAR(255)
        )
    ''')
    connection.commit()
    cursor.close()
    connection.close()


def insertUser(name, email):
    '''
    Insert a new user into the 'users' table.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('''
        INSERT INTO users (name, email) VALUES (%s, %s)
    ''', (name, email))
    connection.commit()
    cursor.close()
    connection.close()


def getUserById(id):
    '''
    Retrieve a user from the 'users' table by ID.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('''
        SELECT * FROM users WHERE id = %s
    ''', (id,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user


def updateUser(id, name, email):
    '''
    Update an existing user in the 'users' table.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('''
        UPDATE users SET name = %s, email = %s WHERE id = %s
    ''', (name, email, id))
    connection.commit()
    cursor.close()
    connection.close()


def deleteUser(id):
    '''
    Delete a user from the 'users' table by ID.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('''
        DELETE FROM users WHERE id = %s
    ''', (id,))
    connection.commit()
    cursor.close()
    connection.close()


def getAllUsers():
    '''
    Retrieve all users from the 'users' table.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute('''
        SELECT * FROM users
    ''')
    users = cursor.fetchall()
    cursor.close()
    connection.close()
    return users