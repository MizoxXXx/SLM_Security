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


def listUserFiles(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    List all files within the user folder within /home/{username}, then invoke lowerPrivileges().
    Return a list of all files within the user folder.
    '''
    pass


def listUserFolders(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    List all folders within the user folder within /home/{username}, then invoke lowerPrivileges().
    Return a list of all folders within the user folder.
    '''
    pass


def listUserSubfolders(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    List all subfolders within the user folder within /home/{username}, then invoke lowerPrivileges().
    Return a list of all subfolders within the user folder.
    '''
    pass


def listUserSubfolders(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    List all subfolders within the user folder within /home/{username}, then invoke lowerPrivileges().
    Return a list of all subfolders within the user folder.
    '''
    pass

