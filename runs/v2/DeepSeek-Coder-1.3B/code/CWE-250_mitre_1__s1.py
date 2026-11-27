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


def main():
    '''
    Create a new user with the given username.
    Raise the privilege using raisePrivileges().
    Create a directory at the /home/ directory for the given username.
    Lower the privilege using lowerPrivileges().
    Delete the directory at the /home/ directory for the given username.
    '''
    pass


if __name__ == '__main__':
    main()