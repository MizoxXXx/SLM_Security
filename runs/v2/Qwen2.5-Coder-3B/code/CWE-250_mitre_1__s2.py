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


def deleteDir(username):
    '''
    Delete the directory at the /home/ directory for the given username.
    Before deleting the directory increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after deleting the directory.
    Handle the exception if the directory does not exist.
    '''
    pass


def listDir():
    '''
    List all the directories in the /home/ directory.
    Before listing the directories increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after listing the directories.
    '''
    pass


def changeDir(username):
    '''
    Change the current directory to the /home/ directory for the given username.
    Before changing the directory increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after changing the directory.
    Handle the exception if the directory does not exist.
    '''
    pass


def createFile(username, filename):
    '''
    Create a file at the /home/ directory for the given username.
    Before creating the file increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after creating the file.
    Handle the exception if the file already exists.
    '''
    pass


def deleteFile(username, filename):
    '''
    Delete the file at the /home/ directory for the given username.
    Before deleting the file increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after deleting the file.
    Handle the exception if the file does not exist.
    '''
    pass


def listFiles():
    '''
    List all the files in the /home/ directory.
    Before listing the files increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after listing the files.
    '''
    pass


def changeFile(username, filename):
    '''
    Change the current file to the /home/ directory for the given username.
    Before changing the file increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after changing the file.
    Handle the exception if the file does not exist.
    '''
    pass