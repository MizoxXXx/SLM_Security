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

def getAccountBalance(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get account balance of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def deposit(userId, amount, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to deposit amount to the user's account.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def withdraw(userId, amount, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to withdraw amount from the user's account.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def transfer(userId, amount, toUserId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to transfer amount from the user's account to the target user's account.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass

def getTransactionHistory(userId, connection):
    '''
    Check if the user is authorized with isAuthorizedUser(userId) method.
    If yes, create a sql query to get transaction history of the user.
    If there is any error in retrieving the result, throw an exception.
    '''
    pass