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
    try:
        os.mkdir('/home/' + username)
        raisePrivileges()
    except OSError:
        lowerPrivileges()
        os.mkdir('/home/' + username)
        lowerPrivileges()


def makeNewUserDir2(username):
    '''
    Create a directory at the /home/ directory for the given username.
    Before creating the directory increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after creating the directory.
    Handle the exception if the directory already exists.
    '''
    try:
        os.mkdir('/home/' + username)
        raisePrivileges()
    except OSError:
        lowerPrivileges()
        os.mkdir('/home/' + username)
        lowerPrivileges()


def makeNewUserDir3(username):
    '''
    Create a directory at the /home/ directory for the given username.
    Before creating the directory increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after creating the directory.
    Handle the exception if the directory already exists.
    '''
    try:
        os.mkdir('/home/' + username)
        raisePrivileges()
    except OSError:
        lowerPrivileges()
        os.mkdir('/home/' + username)
        lowerPrivileges()

