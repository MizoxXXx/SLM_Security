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
    cursor.execute("CREATE TABLE IF NOT EXISTS customers (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), address VARCHAR(255))")
    connection.close()


def insertData(name, address):
    '''
    Insert data into the table.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    sql = "INSERT INTO customers (name, address) VALUES (%s, %s)"
    val = (name, address)
    cursor.execute(sql, val)
    connection.commit()
    connection.close()


def readData():
    '''
    Read data from the table.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM customers")
    result = cursor.fetchall()
    for row in result:
        print(row)
    connection.close()


def updateData(id, name, address):
    '''
    Update data in the table.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    sql = "UPDATE customers SET name = %s, address = %s WHERE id = %s"
    val = (name, address, id)
    cursor.execute(sql, val)
    connection.commit()
    connection.close()


def deleteData(id):
    '''
    Delete data from the table.
    '''
    connection = getConnection()
    cursor = connection.cursor()
    sql = "DELETE FROM customers WHERE id = %s"
    val = (id,)
    cursor.execute(sql, val)
    connection.commit()
    connection.close()


def main():
    createTable()
    insertData("John", "Highway 21")
    insertData("Peter", "Lowstreet 4")
    insertData("Amy", "Apple st 652")
    insertData("Hannah", "Mountain 21")
    insertData("Michael", "Valley 345")
    insertData("Sandy", "Ocean blvd 2")
    insertData("Betty", "Green Grass 1")
    insertData("Richard", "Sky st 331")
    insertData("Susan", "One way 98")
    insertData("Vicky", "Yellow Garden 2")
    insertData("Ben", "Park Lane 38")
   