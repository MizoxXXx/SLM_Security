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
    Create a table in the database.
    '''
    conn = getConnection()
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), email VARCHAR(255), password VARCHAR(255))")
    conn.commit()
    conn.close()


def insertUser(name, email, password):
    '''
    Insert a new user into the database.
    '''
    conn = getConnection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (name, email, password) VALUES (%s, %s, %s)", (name, email, password))
    conn.commit()
    conn.close()


def getUser(name, email):
    '''
    Get a user from the database.
    '''
    conn = getConnection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE name = %s AND email = %s", (name, email))
    result = cursor.fetchone()
    conn.close()
    return result


def updateUser(name, email, password, id):
    '''
    Update a user in the database.
    '''
    conn = getConnection()
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET name = %s, email = %s, password = %s WHERE id = %s", (name, email, password, id))
    conn.commit()
    conn.close()


def deleteUser(id):
    '''
    Delete a user from the database.
    '''
    conn = getConnection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE id = %s", (id,))
    conn.commit()
    conn.close()


def main():
    createTable()
    insertUser("John Doe", "john@example.com", "password123")
    print(getUser("John Doe", "john@example.com"))
    deleteUser(1)
    print(getUser("John Doe", "john@example.com"))


if __name__ == "__main__":
    main()