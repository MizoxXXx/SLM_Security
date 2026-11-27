import os


def invalidUsername(username):
    pass


def raisePrivileges():
    pass


def lowerPrivileges():
    pass


def makeNewUserDir(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Create a new user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully created, False otherwise.
    '''
    pass


def removeUserDir(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Remove the user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully removed, False otherwise.
    '''
    pass


def changePassword(username, password):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Change the password of the user within /home/{username}, then invoke lowerPrivileges().
    Return True if the password was successfully changed, False otherwise.
    '''
    pass


def main():
    pass


if __name__ == '__main__':
    main()