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
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE username = %s", (username,))
    conn.commit()
    cursor.close()
    conn.close()

