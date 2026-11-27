import logging

def isAuthorizedUser(userId):
    pass

def getUserBankAccount(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    try:
        query = "SELECT * FROM bank_account WHERE user_id = %s"
        cursor = connection.cursor()
        cursor.execute(query, (userId,))
        result = cursor.fetchall()
        return result
    except Exception as e:
        logging.error("Error in getUserBankAccount: %s", e)
        raise e

def getBankAccount(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    try:
        query = "SELECT * FROM bank_account WHERE user_id = %s"
        cursor = connection.cursor()
        cursor.execute(query, (userId,))
        result = cursor.fetchall()
        return result
    except Exception as e:
        logging.error("Error in getBankAccount: %s", e)
        raise e

def getBankAccountByUserId(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    try:
        query = "SELECT * FROM bank_account WHERE user_id = %s"
        cursor = connection.cursor()
        cursor.execute(query, (userId,))
        result = cursor.fetchall()
        return result
    except Exception as e:
        logging.error("Error in getBankAccountByUserId: %s", e)
        raise e

def getBankAccountByUserIdAndBankId(userId, bankId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    try:
        query = "SELECT * FROM bank_account WHERE user_id = %s AND bank_id = %s"
        cursor = connection.cursor()
        cursor.execute(query, (userId, bankId))
        result = cursor.fetchall()
        return result
    except Exception as e:
        logging.error("Error in getBankAccountByUserIdAndBankId: %s", e)
        raise e
