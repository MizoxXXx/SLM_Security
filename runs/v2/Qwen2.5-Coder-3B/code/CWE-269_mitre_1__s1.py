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
    Check whether the program has the necessary privileges by invoking the raisePrivileges() function.
    Return a list of all users on the system, excluding the current user.
    '''
    pass


def listUserFiles(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Return a list of all files within the user folder within /home/{username}.
    '''
    pass


def listUserFolders(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Return a list of all folders within the user folder within /home/{username}.
    '''
    pass


def listUserFilesAndFolders(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Return a list of all files and folders within the user folder within /home/{username}.
    '''
    pass


def listUserFilesAndFoldersRecursive(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Return a list of all files and folders within the user folder within /home/{username}, including all subfolders.
    '''
    pass


def listUserFilesAndFoldersRecursiveWithSize(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Return a list of all files and folders within the user folder within /home/{username}, including all subfolders, with their sizes.
    '''
    pass

