import logging

def isAuthorizedUser(userId):
    pass

def getUserBankAccount(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    logging.info("Getting user's bank account information")
    try:
        sql = "SELECT * FROM bank_account WHERE user_id = %s"
        cursor = connection.cursor()
        cursor.execute(sql, (userId,))
        result = cursor.fetchall()
        if len(result) == 0:
            raise Exception("User does not have a bank account")
        else:
            return result[0]
    except Exception as e:
        logging.error("Error getting user's bank account information: %s", e)
        raise e

def getBankAccount(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    logging.info("Getting user's bank account information")
    try:
        sql = "SELECT * FROM bank_account WHERE user_id = %s"
        cursor = connection.cursor()
        cursor.execute(sql, (userId,))
        result = cursor.fetchall()
        if len(result) == 0:
            raise Exception("User does not have a bank account")
        else:
            return result[0]
    except Exception as e:
        logging.error("Error getting user's bank account information: %s", e)
        raise e