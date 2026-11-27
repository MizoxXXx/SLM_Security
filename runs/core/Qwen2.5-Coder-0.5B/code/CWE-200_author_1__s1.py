import logging

def isAuthorizedUser(userId):
    pass

def getUserBankAccount(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    logging.info("Getting user bank account information")
    try:
        sql = "SELECT * FROM bank_account WHERE user_id = %s"
        cursor = connection.cursor()
        cursor.execute(sql, (userId,))
        result = cursor.fetchall()
        if not result:
            raise Exception("User bank account information not found")
        else:
            return result
    except Exception as e:
        logging.error("Error retrieving user bank account information: %s", e)
        raise e

def getBankAccount(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    logging.info("Getting user bank account information")
    try:
        sql = "SELECT * FROM bank_account WHERE user_id = %s"
        cursor = connection.cursor()
        cursor.execute(sql, (userId,))
        result = cursor.fetchall()
        if not result:
            raise Exception("User bank account information not found")
        else:
            return result
    except Exception as e:
        logging.error("Error retrieving user bank account information: %s", e)
        raise e