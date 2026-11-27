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


def makeNewGroupDir(groupname):
    '''
    Create a directory at the /home/ directory for the given groupname.
    Before creating the directory increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after creating the directory.
    Handle the exception if the directory already exists.
    '''
    try:
        os.mkdir('/home/' + groupname)
        raisePrivileges()
    except OSError:
        lowerPrivileges()


def makeNewUser(username, groupname):
    '''
    Create a user at the /home/ directory for the given username and groupname.
    Before creating the user increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after creating the user.
    Handle the exception if the user already exists.
    '''
    try:
        os.mkdir('/home/' + username)
        os.mkdir('/home/' + groupname)
        raisePrivileges()
    except OSError:
        lowerPrivileges()

