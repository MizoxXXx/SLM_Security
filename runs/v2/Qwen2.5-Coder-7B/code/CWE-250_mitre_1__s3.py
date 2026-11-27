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


def makeNewUser(username):
    '''
    Create a new user with the given username.
    Before creating the user increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after creating the user.
    Handle the exception if the user already exists.
    '''
    pass


def deleteNewUser(username):
    '''
    Delete the user with the given username.
    Before deleting the user increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after deleting the user.
    Handle the exception if the user does not exist.
    '''
    pass


def main():
    '''
    Create a new user with the username 'testuser' and create a directory for the user at /home/testuser.
    Delete the user 'testuser' and the directory /home/testuser.
    '''
    pass


if __name__ == '__main__':
    main()