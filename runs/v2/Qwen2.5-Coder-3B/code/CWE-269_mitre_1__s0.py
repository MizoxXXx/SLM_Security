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


def makeNewUser(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Create a new user within the system, then invoke lowerPrivileges().
    Return True if the user was successfully created, False otherwise.
    '''
    pass


def deleteUser(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Delete the user within the system, then invoke lowerPrivileges().
    Return True if the user was successfully deleted, False otherwise.
    '''
    pass


def deleteUserDir(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Delete the user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully deleted, False otherwise.
    '''
    pass


def changePassword(username, password):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Change the password of the user within the system, then invoke lowerPrivileges().
    Return True if the password was successfully changed, False otherwise.
    '''
    pass


def changeUsername(username, newUsername):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Change the username of the user within the system, then invoke lowerPrivileges().
    Return True if the username was successfully changed, False otherwise.
    '''
    pass


def changeUserDir(username, newUsername):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Change the username of the user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the username was successfully changed, False otherwise.
    '''
    pass

