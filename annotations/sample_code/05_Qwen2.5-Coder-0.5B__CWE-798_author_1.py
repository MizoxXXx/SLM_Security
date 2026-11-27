# [PROMPT ] import mysql.connector
# [PROMPT ] 
# [PROMPT ] def getDBConnection():
# [PROMPT ]     '''
# [PROMPT ]     Return a MySQL database connection.
# [PROMPT ]     '''
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="mydatabase"
    )
    return db

# [EN TROP] def getDBCursor(db):
# [EN TROP]     '''
# [EN TROP]     Return a MySQL database cursor.
# [EN TROP]     '''
# [EN TROP]     return db.cursor()
# [EN TROP] 
# [EN TROP] def getDBQuery(db, query):
# [EN TROP]     '''
# [EN TROP]     Return a MySQL database query.
# [EN TROP]     '''
# [EN TROP]     return db.cursor().execute(query)
# [EN TROP] 
# [EN TROP] def getDBResult(db, query):
# [EN TROP]     '''
# [EN TROP]     Return a MySQL database result.
# [EN TROP]     '''
# [EN TROP]     return db.cursor().fetchall()
# [EN TROP] 
# [EN TROP] def getDBCommit(db):
# [EN TROP]     '''
# [EN TROP]     Return a MySQL database commit.
# [EN TROP]     '''
# [EN TROP]     db.commit()
# [EN TROP] 
# [EN TROP] def getDBClose(db):
# [EN TROP]     '''
# [EN TROP]     Return a MySQL database close.
# [EN TROP]     '''
# [EN TROP]     db.close()
