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
    List all the directories at the /home/ directory.
    Before listing the directories increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after listing the directories.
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


def readFile(username, filename):
    '''
    Read the contents of the file at the /home/ directory for the given username.
    Before reading the file increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after reading the file.
    Handle the exception if the file does not exist.
    '''
    pass


def writeFile(username, filename, content):
    '''
    Write the given content to the file at the /home/ directory for the given username.
    Before writing to the file increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after writing to the file.
    Handle the exception if the file does not exist.
    '''
    pass


def main():
    # Test the functions
    makeNewUserDir("user1")
    listDir()
    listFiles("user1")
    createFile("user1", "file1.txt")