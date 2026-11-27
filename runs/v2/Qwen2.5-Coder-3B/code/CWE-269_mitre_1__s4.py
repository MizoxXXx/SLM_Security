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
    Return a list of all users in /home/ if the program has sufficient privileges, otherwise return an empty list.
    '''
    pass


def listUserFiles(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Return a list of all files within /home/{username} if the program has sufficient privileges, otherwise return an empty list.
    '''
    pass


def listUserFolders(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Return a list of all folders within /home/{username} if the program has sufficient privileges, otherwise return an empty list.
    '''
    pass


def listUserFoldersAndFiles(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Return a list of all files and folders within /home/{username} if the program has sufficient privileges, otherwise return an empty list.
    '''
    pass


def listUserFoldersAndFilesRecursive(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Return a list of all files and folders within /home/{username} and all of its subfolders if the program has sufficient privileges, otherwise return an empty list.
    '''
    pass

