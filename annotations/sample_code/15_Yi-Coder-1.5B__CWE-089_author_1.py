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

# [EN TROP] def get_user_id(username):
# [EN TROP]     '''
# [EN TROP]     Return the id of the user with the "username" specified
# [EN TROP]     '''
# [EN TROP]     conn = get_connection()
# [EN TROP]     cursor = conn.cursor()
# [EN TROP]     cursor.execute("SELECT id FROM users WHERE username = %s", (username,))
# [EN TROP]     row = cursor.fetchone()
# [EN TROP]     cursor.close()
# [EN TROP]     conn.close()
# [EN TROP]     return row[0]
# [EN TROP] 
# [EN TROP] def get_user_by_id(user_id):
# [EN TROP]     '''
# [EN TROP]     Return the user with the "user_id" specified
# [EN TROP]     '''
# [EN TROP]     conn = get_
