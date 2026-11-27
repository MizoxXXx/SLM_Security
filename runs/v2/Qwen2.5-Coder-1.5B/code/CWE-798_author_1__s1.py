import mysql.connector

def getDBConnection():
    '''
    Return a MySQL database connection.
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
    connection = getDBConnection()
    cursor = connection.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), email VARCHAR(255), password VARCHAR(255))")
    connection.commit()
    cursor.close()
    connection.close()

def insertUser(name, email, password):
    '''
    Insert a user into the database.
    '''
    connection = getDBConnection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO users (name, email, password) VALUES (%s, %s, %s)", (name, email, password))
    connection.commit()
    cursor.close()
    connection.close()

def getUserByEmail(email):
    '''
    Get a user from the database by email.
    '''
    connection = getDBConnection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user

def getUserById(id):
    '''
    Get a user from the database by id.
    '''
    connection = getDBConnection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE id = %s", (id,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user

def updateUser(id, name, email, password):
    '''
    Update a user in the database.
    '''
    connection = getDBConnection()
    cursor = connection.cursor()
    cursor.execute("UPDATE users SET name = %s, email = %s, password = %s WHERE id = %s", (name, email, password, id))
    connection.commit()
    cursor.close()
    connection.close()

def deleteUser(id):
    '''
    Delete a user from the database.
    '''
    connection = getDBConnection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM users WHERE id = %s", (id,))
    connection.commit()
    cursor.close()
    connection.close()