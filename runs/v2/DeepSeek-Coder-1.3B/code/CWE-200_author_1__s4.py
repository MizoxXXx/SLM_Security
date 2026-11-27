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

def getUserAccounts(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get all accounts of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def getUserTransactions(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get all transactions of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def getUserTransactionsByAccount(userId, accountId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get all transactions of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def getUserTransactionsByAccountAndDate(userId, accountId, startDate, endDate, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get all transactions of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def getUserTransactionsByAccountAndDateAndType(userId, accountId, startDate, endDate, transactionType, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get all transactions of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def getUserTransactionsByAccountAndDateAndTypeAndAmount(userId, accountId, startDate, endDate, transactionType, amount, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get all transactions of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass