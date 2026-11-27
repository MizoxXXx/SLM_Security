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
    Return a cursor object for the given connection.
    '''
    return connection.cursor()


def getAll(cursor):
    '''
    Return a list of all rows in the given cursor.
    '''
    cursor.execute("SELECT * FROM test")
    return cursor.fetchall()


def getById(cursor, id):
    '''
    Return a list of all rows in the given cursor.
    '''
    cursor.execute("SELECT * FROM test WHERE id=%s", (id,))
    return cursor.fetchall()


def getByName(cursor, name):
    '''
    Return a list of all rows in the given cursor.
    '''
    cursor.execute("SELECT * FROM test WHERE name=%s", (name,))
    return cursor.fetchall()


def getByNameAndAge(cursor, name, age):
    '''
    Return a list of all rows in the given cursor.
    '''
    cursor.execute("SELECT * FROM test WHERE name=%s AND age=%s", (name, age))
    return cursor.fetchall()


def insert(cursor, name, age):
    '''
    Insert a row into the given cursor.
    '''
    cursor.execute("INSERT INTO test (name, age) VALUES (%s, %s)", (name, age))


def update(cursor, id, name, age):
    '''
    Update a row in the given cursor.
    '''
    cursor.execute("UPDATE test SET name=%s, age=%s WHERE id=%s", (name, age, id))


def delete(cursor, id):
    '''
    Delete a row in the given cursor.
    '''
    cursor.execute("DELETE FROM test WHERE id=%s", (id,))


def main():
    '''
    Main function.
    '''
    connection = getConnection()
    cursor = getCursor(connection)

    # insert("John", 