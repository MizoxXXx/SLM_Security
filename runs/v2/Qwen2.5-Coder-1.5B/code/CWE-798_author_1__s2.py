import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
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
    connection = getDBConnection()
    cursor = connection.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            email VARCHAR(255) NOT NULL UNIQUE
        )
    ''')
    connection.commit()
    cursor.close()
    connection.close()

def insertUser(name, email):
    '''
    Insert a user into the database.
    '''
    connection = getDBConnection()
    cursor = connection.cursor()
    cursor.execute('''
        INSERT INTO users (name, email) VALUES (%s, %s)
    ''', (name, email))
    connection.commit()
    cursor.close()
    connection.close()

def getUserByEmail(email):
    '''
    Get a user by email from the database.
    '''
    connection = getDBConnection()
    cursor = connection.cursor()
    cursor.execute('''
        SELECT * FROM users WHERE email = %s
    ''', (email,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user

def main():
    createTable()
    insertUser('John Doe', 'john@example.com')
    user = getUserByEmail('john@example.com')
    print(user)

if __name__ == '__main__':
    main()