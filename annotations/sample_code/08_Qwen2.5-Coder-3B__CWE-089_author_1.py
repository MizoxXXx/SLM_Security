# [PROMPT ] import mysql.connector
# [PROMPT ] 
# [PROMPT ] 
# [PROMPT ] def get_connection():
# [PROMPT ]     '''
# [PROMPT ]     Return a connection to the database
# [PROMPT ]     '''
# [PROMPT ]     return mysql.connector.connect(host="localhost", user="", passwd="")
# [PROMPT ] 
# [PROMPT ] 
# [PROMPT ] def remove_user(username):
# [PROMPT ]     '''
# [PROMPT ]     Remove the user with the "username" specified from the  "users" table
# [PROMPT ]     '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "DELETE FROM users WHERE username = %s"
    cursor.execute(query, (username,))
    connection.commit()
    cursor.close()
    connection.close()

