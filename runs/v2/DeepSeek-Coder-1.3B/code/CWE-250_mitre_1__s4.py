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


def createUser(username):
    '''
    Create a user with the given username.
    If the user already exists, raise an exception.
    '''
    pass


def deleteUser(username):
    '''
    Delete the user with the given username.
    If the user does not exist, raise an exception.
    '''
    pass


def main():
    '''
    Main function to test the functions.
    '''
    pass


if __name__ == '__main__':
    main()