import logging

def isAuthorizedUser(userId):
    pass

def getUserBankAccount(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    logging.debug("getUserBankAccount(userId=%s, connection=%s)", userId, connection)
    query = "SELECT * FROM bank_account WHERE user_id = %s"
    try:
        cursor = connection.cursor()
        cursor.execute(query, (userId,))
        result = cursor.fetchone()
        if result is None:
            raise Exception("User not found")
        return result
    except Exception as e:
        logging.error("Error retrieving user bank account: %s", e)
        raise e

def getUserBankAccountByUserId(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    logging.debug("getUserBankAccountByUserId(userId=%s, connection=%s)", userId, connection)
    query = "SELECT * FROM bank_account WHERE user_id = %s"