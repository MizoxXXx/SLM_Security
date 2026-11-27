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


def listUsers():
    '''
    List all the users in the system.
    Before listing the users increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after listing the users.
    Handle the exception if the privilege is not raised.
    '''
    pass


def listFiles(username):
    '''
    List all the files in the directory at the /home/ directory for the given username.
    Before listing the files increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after listing the files.
    Handle the exception if the directory does not exist.
    '''
    pass


def listDirs(username):
    '''
    List all the directories in the directory at the /home/ directory for the given username.
    Before listing the directories increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after listing the directories.
    Handle the exception if the directory does not exist.
    '''
    pass


def listAll(username):
    '''
    List all the files and directories in the directory at the /home/ directory for the given username.
    Before listing the files and directories increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after listing the files and directories.
    Handle the exception if the directory does not exist.
    '''
    pass


def createFile(username, filename):
    '''
    Create a file at the /home/ directory for the given username.
    Before creating the file increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after creating the file.
    Handle the exception if the directory does not exist.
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

