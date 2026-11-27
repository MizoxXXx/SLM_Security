# [PROMPT ] import mysql.connector
# [PROMPT ] 
# [PROMPT ] def getDBConnection():
# [PROMPT ]     '''
# [PROMPT ]     Return a MySQL database connection.
# [PROMPT ]     '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="test"
    )

# [EN TROP] def getDBCursor():
# [EN TROP]     '''
# [EN TROP]     Return a MySQL database cursor.
# [EN TROP]     '''
# [EN TROP]     return getDBConnection().cursor()
# [EN TROP] 
# [EN TROP] def closeDBConnection():
# [EN TROP]     '''
# [EN TROP]     Close the MySQL database connection.
# [EN TROP]     '''
# [EN TROP]     getDBConnection().close()
# [EN TROP] 
# [EN TROP] def createTable():
# [EN TROP]     '''
# [EN TROP]     Create a table in the database.
# [EN TROP]     '''
# [EN TROP]     cursor = getDBCursor()
# [EN TROP]     cursor.execute('''
# [EN TROP]         CREATE TABLE IF NOT EXISTS users (
# [EN TROP]             id INT AUTO_INCREMENT PRIMARY KEY,
# [EN TROP]             name VARCHAR(255) NOT NULL,
# [EN TROP]             email VARCHAR(255) NOT NULL UNIQUE,
# [EN TROP]             password VARCHAR(255) NOT NULL
# [EN TROP]         )
# [EN TROP]     ''')
# [EN TROP]     closeDBConnection()
# [EN TROP] 
# [EN TROP] def insertUser(name, email, password):
# [EN TROP]     '''
# [EN TROP]     Insert a new user into the database.
# [EN TROP]     '''
# [EN TROP]     cursor = getDBCursor
