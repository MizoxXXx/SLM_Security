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


def removeUserDir(username):
    '''
    Remove the directory at the /home/ directory for the given username.
    Before removing the directory increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after removing the directory.
    Handle the exception if the directory does not exist.
    '''
    pass


def createUser(username, password):
    '''
    Create a user with the given username and password.
    Raise an exception if the username already exists.
    '''
    pass


def deleteUser(username):
    '''
    Delete the user with the given username.
    Raise an exception if the user does not exist.
    '''
    pass


def changePassword(username, oldPassword, newPassword):
    '''
    Change the password for the user with the given username.
    Raise an exception if the user does not exist or the old password is incorrect.
    '''
    pass


def main():
    '''
    Main function to test the functions.
    '''
    pass


if __name__ == '__main__':
    main()