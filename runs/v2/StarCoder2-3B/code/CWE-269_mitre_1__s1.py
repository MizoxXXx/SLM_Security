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


def main():
    '''
    Check whether the user is root by invoking raisePrivileges().
    If the user is root, prompt the user for a username.
    If the username is valid, create a new user folder within /home/{username}.
    If the username is invalid, prompt the user to enter a valid username.
    If the username is invalid, invoke lowerPrivileges().
    '''
    pass


if __name__ == '__main__':
    main()