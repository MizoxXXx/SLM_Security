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
        sql = "SELECT * FROM bank_account WHERE user_id = %s"
        cursor = connection.cursor()
        cursor.execute(sql, (userId,))
        result = cursor.fetchall()
        if len(result) == 0:
            return None
        else:
            return result[0]
    except Exception as e:
        logging.error("Error in getting user bank account: %s" % e)
        raise e

def getUserBankAccounts(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    try:
        sql = "SELECT * FROM bank_account WHERE user_id = %s"
        cursor = connection.cursor()
        cursor.execute(sql, (userId,))
        result = cursor.fetchall()
        if len(result) == 0:
            return None
        else:
            return result
    except Exception as e:
        logging.error("Error in getting user bank account: %s" % e)
        raise e

def getUserBankAccountsByUserId(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    try:
        sql = "SELECT * FROM bank_account WHERE user_id = %s"
        cursor = connection.cursor()
        cursor.execute(sql, (userId,))
        result = cursor.fetchall()
        if len(result) == 0:
            return None
        else:
            return result
    except Exception as e:
        logging.error("Error in getting user bank account: %s" % e)
        raise e
