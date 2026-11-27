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
        os.mkdir("/home/" + username)
        raisePrivileges()
        os.rmdir("/home/" + username)
        lowerPrivileges()
    except OSError:
        pass

def main():
    username = input("Enter username: ")
    makeNewUserDir(username)
