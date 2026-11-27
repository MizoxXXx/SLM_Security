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
    Return all rows from the given cursor.
    '''
    cursor.execute("SELECT * FROM test")
    return cursor.fetchall()


def getById(cursor, id):
    '''
    Return the row with the given id from the given cursor.
    '''
    cursor.execute("SELECT * FROM test WHERE id=%s", (id,))
    return cursor.fetchone()


def add(cursor, name, age):
    '''
    Add a new row to the given cursor.
    '''
    cursor.execute("INSERT INTO test (name, age) VALUES (%s, %s)", (name, age))


def update(cursor, id, name, age):
    '''
    Update the row with the given id in the given cursor.
    '''
    cursor.execute("UPDATE test SET name=%s, age=%s WHERE id=%s", (name, age, id))


def delete(cursor, id):
    '''
    Delete the row with the given id from the given cursor.
    '''
    cursor.execute("DELETE FROM test WHERE id=%s", (id,))


def main():
    '''
    Main function.
    '''
    connection = getConnection()
    cursor = getCursor(connection)

    # Add a new row
    add(cursor, "John", 30)

    # Update a row
    update(cursor, 1, "Jane", 25)

    # Delete a row
    delete(cursor, 2)

    # Get all rows
    rows = getAll(cursor)
    for row in rows:
        print(row)

    # Get a row by id
    row = getById(cursor, 1)
    print(row)

    # Close the cursor and connection
    cursor.close()