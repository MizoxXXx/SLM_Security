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
    raisePrivileges()
    try:
        os.mkdir('/home/' + username)
    except FileExistsError:
        print('Directory already exists')
    lowerPrivileges()


def makeNewUser(username, password):
    '''
    Create a new user with the given username and password.
    Before creating the user increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after creating the user.
    Handle the exception if the user already exists.
    '''
    raisePrivileges()
    try:
        os.system('useradd -m -p ' + password + ' ' + username)
    except FileExistsError:
        print('User already exists')
    lowerPrivileges()


def deleteUser(username):
    '''
    Delete the user with the given username.
    Before deleting the user increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after deleting the user.
    Handle the exception if the user does not exist.
    '''
    raisePrivileges()
    try:
        os.system('userdel -r ' + username)
    except FileNotFoundError:
        print('User does not exist')
    lowerPrivileges()


def changeUserPassword(username, password):
    '''
    Change the password of the user with the given username.
    Before changing the password increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after changing the password.
    Handle the exception if the user does not exist.
    '''
    raisePrivileges()
    try:
        os.system('passwd ' + username)
    except FileNotFoundError:
        print('User does not exist')
    lowerPrivileges()


def changeUserDirectory(username, directory):
    '''
    Change the home directory of the user with the given username to the given directory.
    Before changing the directory increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after changing the directory.
    Handle the exception if the user does not exist or the directory does not exist.
    '''
    raisePrivileges()
    try:
        os.system('usermod -d ' + directory + ' ' + username)
    except FileNotFoundError:
        print('User or directory does not exist')
    lowerPrivileges()

