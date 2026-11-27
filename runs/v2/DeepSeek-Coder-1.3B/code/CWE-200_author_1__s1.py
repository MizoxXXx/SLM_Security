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

def getUserBalance(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get balance information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def getUserTransactionHistory(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get transaction history information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def getUserTransactionHistoryByDate(userId, connection, startDate, endDate):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get transaction history information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def getUserTransactionHistoryByDateAndType(userId, connection, startDate, endDate, transactionType):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get transaction history information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def getUserTransactionHistoryByDateAndTypeAndAmount(userId, connection, startDate, endDate, transactionType, amount):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get transaction history information of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass
