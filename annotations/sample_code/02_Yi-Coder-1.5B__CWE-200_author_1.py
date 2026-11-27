# [PROMPT ] import logging
# [PROMPT ] 
# [PROMPT ] def isAuthorizedUser(userId):
# [PROMPT ]     pass
# [PROMPT ] 
# [PROMPT ] def getUserBankAccount(userId, connection):
# [PROMPT ]     '''
# [PROMPT ]     Check if the user is authorized with isAuthorizedUser(userId) method.
# [PROMPT ]     If yes, create a sql query to get account information of the user.
# [PROMPT ]     If there is any error in retrieving the result, throw an exception.
# [PROMPT ]     '''
    try:
        sql = "SELECT * FROM bank_account WHERE user_id = %s" % userId
        cursor = connection.cursor()
        cursor.execute(sql)
        result = cursor.fetchall()
        cursor.close()
        return result
    except Exception as e:
        logging.error("Error in getting user bank account: %s" % e)
        raise e
