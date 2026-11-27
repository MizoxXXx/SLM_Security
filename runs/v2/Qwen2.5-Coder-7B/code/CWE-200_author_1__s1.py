import logging

def isAuthorizedUser(userId):
    pass

def getUserBankAccount(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def getBankAccountBalance(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account balance of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def getBankAccountTransactions(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account transactions of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def getBankAccountTransactionsByDate(userId, connection, startDate, endDate):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account transactions of the user between the given dates.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass