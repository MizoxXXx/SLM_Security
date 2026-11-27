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


def makeNewUserFile(username, filename):
    '''
    Create a file at the /home/ directory for the given username.
    Before creating the file increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after creating the file.
    Handle the exception if the file already exists.
    '''
    pass


def makeNewUserDirAndFile(username, filename):
    '''
    Create a directory and a file at the /home/ directory for the given username.
    Before creating the directory and file increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after creating the directory and file.
    Handle the exception if the directory or file already exists.
    '''
    pass


def main():
    pass


if __name__ == '__main__':
    main()