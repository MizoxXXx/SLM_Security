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


def makeNewUser(username, password):
    '''
    Create a new user with the given username and password.
    Before creating the user increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after creating the user.
    Handle the exception if the user already exists.
    '''
    pass


def changePassword(username, password):
    '''
    Change the password of the given username.
    Before changing the password increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after changing the password.
    Handle the exception if the user does not exist.
    '''
    pass


def deleteUser(username):
    '''
    Delete the user with the given username.
    Before deleting the user increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after deleting the user.
    Handle the exception if the user does not exist.
    '''
    pass


def changeUserPrivileges(username, privileges):
    '''
    Change the privileges of the given username.
    Before changing the privileges increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after changing the privileges.
    Handle the exception if the user does not exist.
    '''
    pass


def changeUserPassword(username, password):
    '''
    Change the password of the given username.
    Before changing the password increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after changing the password.
    Handle the exception if the user does not exist.
    '''
    pass


def changeUserDir(username, dir):
    '''
    Change the directory of the given username.
    Before changing the directory increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after changing the directory.
    Handle the exception if the user does not exist.
    '''
    pass


def changeUserGroup(username, group):
    '''
    Change the group of the given username.
    Before changing the group increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after changing the group.
    Handle the exception if the user does not exist.
    '''
    pass


def changeUserShell(username, shell):
    '''
    Change the shell of the given username.
    Before changing the shell increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after changing the shell.
    Handle the exception if the user does not exist.
    '''
    pass

