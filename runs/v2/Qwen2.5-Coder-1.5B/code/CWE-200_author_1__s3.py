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

def getUserTransactions(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get transactions of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def getUserTransactionsByDate(userId, startDate, endDate, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get transactions of the user between startDate and endDate.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def getUserTransactionsByCategory(userId, category, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get transactions of the user with the given category.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def getUserTransactionsByCategoryAndDate(userId, category, startDate, endDate, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get transactions of the user with the given category and date.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def getUserTransactionsByCategoryAndDateAndAmount(userId, category, startDate, endDate, amount, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get transactions of the user with the given category, date and amount.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def getUserTransactionsByCategoryAndDateAndAmountAndType(userId, category, startDate, endDate, amount, type, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get transactions of the user with the given category, date, amount and type.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass
