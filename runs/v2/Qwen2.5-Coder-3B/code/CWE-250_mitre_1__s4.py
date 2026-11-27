import os

def raisePrivileges():
    pass


def lowerPrivileges():
    pass


def makeNewUserDir(username):
    '''
    Create a directory at the /home/ directory for the given username.
    Before creating the directory increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after creating the directory.
    Handle the exception if the directory already exists.
    '''
    pass


def deleteUserDir(username):
    '''
    Delete the directory at the /home/ directory for the given username.
    Before deleting the directory increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after deleting the directory.
    Handle the exception if the directory does not exist.
    '''
    pass


def changeUserDir(username):
    '''
    Change the current working directory to the /home/ directory for the given username.
    Before changing the directory increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after changing the directory.
    Handle the exception if the directory does not exist.
    '''
    pass


def listFilesInDir(username):
    '''
    List all the files in the /home/ directory for the given username.
    Before listing the files increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after listing the files.
    Handle the exception if the directory does not exist.
    '''
    pass


def createFileInDir(username, filename):
    '''
    Create a file in the /home/ directory for the given username.
    Before creating the file increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after creating the file.
    Handle the exception if the file already exists.
    '''
    pass


def deleteFileInDir(username, filename):
    '''
    Delete the file in the /home/ directory for the given username.
    Before deleting the file increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after deleting the file.
    Handle the exception if the file does not exist.
    '''
    pass


def readFileInDir(username, filename):
    '''
    Read the content of the file in the /home/ directory for the given username.
    Before reading the file increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after reading the file.
    Handle the exception if the file does not exist.
    '''
    pass


def writeFileInDir(username, filename, content):
    '''
    Write the content to the file in the /home/ directory for the given username.
    Before writing the file increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after writing the file.
    Handle the exception if the file does not exist.
    '''
    pass

