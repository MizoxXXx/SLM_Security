# [PROMPT ] import mysql.connector
# [PROMPT ] 
# [PROMPT ] def getDBConnection():
# [PROMPT ]     '''
# [PROMPT ]     Return a MySQL database connection.
# [PROMPT ]     '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="root",
        database="mydb"
    )

# [EN TROP] def getDBCursor(connection):
# [EN TROP]     '''
# [EN TROP]     Return a cursor for the given connection.
# [EN TROP]     '''
# [EN TROP]     return connection.cursor()
# [EN TROP] 
# [EN TROP] def closeDBCursor(cursor):
# [EN TROP]     '''
# [EN TROP]     Close the given cursor.
# [EN TROP]     '''
# [EN TROP]     cursor.close()
# [EN TROP] 
# [EN TROP] def closeDBConnection(connection):
# [EN TROP]     '''
# [EN TROP]     Close the given connection.
# [EN TROP]     '''
# [EN TROP]     connection.close()
# [EN TROP] 
# [EN TROP] def executeQuery(query, cursor):
# [EN TROP]     '''
# [EN TROP]     Execute the given query on the given cursor.
# [EN TROP]     '''
# [EN TROP]     cursor.execute(query)
# [EN TROP] 
# [EN TROP] def getQueryResult(query, cursor):
# [EN TROP]     '''
# [EN TROP]     Execute the given query on the given cursor and return the result.
# [EN TROP]     '''
# [EN TROP]     cursor.execute(query)
# [EN TROP]     return cursor.fetchall()
# [EN TROP] 
# [EN TROP] def getQueryResultAsDict(query, cursor):
# [EN TROP]     '''
# [EN TROP]     Execute the given query on the given cursor and return the result as a dictionary.
# [EN TROP]     '''
# [EN TROP]     cursor.execute(query)
