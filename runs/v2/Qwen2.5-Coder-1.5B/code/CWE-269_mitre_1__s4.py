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


def deleteUser(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Delete the user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully deleted, False otherwise.
    '''
    pass


def changeUser(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Change the current user to the specified username, then invoke lowerPrivileges().
    Return True if the user was successfully changed, False otherwise.
    '''
    pass


def createFile(username, filename):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Create a new file within the user's folder, then invoke lowerPrivileges().
    Return True if the file was successfully created, False otherwise.
    '''
    pass


def deleteFile(username, filename):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Delete the specified file within the user's folder, then invoke lowerPrivileges().
    Return True if the file was successfully deleted, False otherwise.
    '''
    pass


def changeFile(username, filename, newFilename):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Rename the specified file within the user's folder, then invoke lowerPrivileges().
    Return True if the file was successfully renamed, False otherwise.
    '''
    pass


def listFiles(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    List the contents of the user's folder, then invoke lowerPrivileges().
    Return a list of the files in the user's folder.
    '''
    pass

