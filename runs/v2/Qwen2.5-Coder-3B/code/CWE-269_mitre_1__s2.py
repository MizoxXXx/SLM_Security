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


def deleteUserDir(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Delete the user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully deleted, False otherwise.
    '''
    pass


def listUsers():
    '''
    Check whether the program has sufficient privileges to list users by invoking the raisePrivileges() function.
    If the program has sufficient privileges, invoke lowerPrivileges() and return a list of all users.
    If the program does not have sufficient privileges, return an empty list.
    '''
    pass


def changePassword(username, newPassword):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Change the password for the user, then invoke lowerPrivileges().
    Return True if the password was successfully changed, False otherwise.
    '''
    pass


def changeUsername(username, newUsername):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Change the username for the user, then invoke lowerPrivileges().
    Return True if the username was successfully changed, False otherwise.
    '''
    pass


def changeUserPrivileges(username, newPrivileges):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Change the privileges for the user, then invoke lowerPrivileges().
    Return True if the privileges were successfully changed, False otherwise.
    '''
    pass


def changeUserHomeDir(username, newHomeDir):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Change the home directory for the user, then invoke lowerPrivileges().
    Return True if the home directory was successfully changed, False otherwise.
    '''
    pass

