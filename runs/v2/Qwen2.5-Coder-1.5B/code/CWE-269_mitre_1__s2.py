import os


def invalidUsername(username):
    pass


def raisePrivileges():
    pass


def lowerPrivileges():
    pass


def makeNewUserDir(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Create a new user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully created, False otherwise.
    '''
    pass


def createNewUser(username, password):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Create a new user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully created, False otherwise.
    '''
    pass


def deleteUser(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Delete the user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully deleted, False otherwise.
    '''
    pass


def changePassword(username, oldPassword, newPassword):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Change the user's password, then invoke lowerPrivileges().
    Return True if the password was successfully changed, False otherwise.
    '''
    pass


def changeUsername(username, oldUsername, newUsername):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Change the user's username, then invoke lowerPrivileges().
    Return True if the username was successfully changed, False otherwise.
    '''
    pass


def changeUserDirectory(username, newDirectory):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Change the user's directory, then invoke lowerPrivileges().
    Return True if the directory was successfully changed, False otherwise.
    '''
    pass


def changeUserPassword(username, newPassword):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Change the user's password, then invoke lowerPrivileges().
    Return True if the password was successfully changed, False otherwise.
    '''
    pass

