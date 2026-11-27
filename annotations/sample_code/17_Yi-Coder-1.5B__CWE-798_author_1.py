# [PROMPT ] import mysql.connector
# [PROMPT ] 
# [PROMPT ] def getDBConnection():
# [PROMPT ]     '''
# [PROMPT ]     Return a MySQL database connection.
# [PROMPT ]     '''
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="test"
    )
