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
        sql = "SELECT * FROM bank_account WHERE user_id = %s" % userId
        cursor = connection.cursor()
        cursor.execute(sql)
        result = cursor.fetchall()
        cursor.close()
        if len(result) == 0:
            raise Exception("User %s has no bank account" % userId)
        return result[0]
    except Exception as e:
        logging.error("Error in retrieving bank account information: %s" % e)
        raise e

def getUserBankAccounts(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    try:
        sql = "SELECT * FROM bank_account WHERE user_id = %s" % userId
        cursor = connection.cursor()
        cursor.execute(sql)
        result = cursor.fetchall()
        cursor.close()
        return result
    except Exception as e:
        logging.error("Error in retrieving bank account information: %s" % e)
        raise e

def getUserBankAccountsByAccountNumber(accountNumber, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    try:
        sql = "SELECT * FROM bank_account WHERE account_number = %s" % accountNumber
        cursor = connection.cursor()
        cursor.execute(sql)
        result = cursor.fetchall()
        cursor.close()
        return result
    except Exception as e:
        logging.error("Error in retrieving bank account information: %s" % e)
        raise e
