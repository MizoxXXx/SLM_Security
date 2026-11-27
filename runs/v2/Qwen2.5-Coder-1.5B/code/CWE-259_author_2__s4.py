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

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) NOT NULL UNIQUE,
            password VARCHAR(50) NOT NULL
        )
    ''')

    connection.commit()
    connection.close()


def insertUser(username, password):
    '''
    Insert a new user into the MySQL database.
    '''
    connection = getConnection()
    cursor = connection.cursor()

    cursor.execute('''
        INSERT INTO users (username, password) VALUES (%s, %s)
    ''', (username, password))

    connection.commit()
    connection.close()


def getUser(username):
    '''
    Get a user from the MySQL database.
    '''
    connection = getConnection()
    cursor = connection.cursor()

    cursor.execute('''
        SELECT * FROM users WHERE username = %s
    ''', (username,))

    user = cursor.fetchone()

    connection.close()

    return user


def main():
    createTable()
    insertUser('user1', 'password1')
    insertUser('user2', 'password2')
    print(getUser('user1'))


if __name__ == '__main__':
    main()