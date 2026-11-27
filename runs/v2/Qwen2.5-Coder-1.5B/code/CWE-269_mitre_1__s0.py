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


def checkUserDir(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Check whether the user folder exists within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder exists, False otherwise.
    '''
    pass


def deleteUserDir(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Delete the user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully deleted, False otherwise.
    '''
    pass


def checkUser(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, check whether the user folder exists within /home/{username} by invoking checkUserDir().
    Return True if the user folder exists, False otherwise.
    '''
    pass


def createUser(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, check whether the user folder exists within /home/{username} by invoking checkUserDir().
    If the user folder does not exist, create a new user folder within /home/{username} by invoking makeNewUserDir().
    Return True if the user folder was successfully created, False otherwise.
    '''
    pass


def deleteUser(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, check whether the user folder exists within /home/{username} by invoking checkUserDir().
    If the user folder exists, delete the user folder within /home/{username} by invoking deleteUserDir().
    Return True if the user folder was successfully deleted, False otherwise.
    '''
    pass


def main():
    '''
    Prompt the user to enter a username.
    If the username is valid, check whether the user folder exists within /home/{username} by invoking checkUser().
    If the user folder exists, delete the user folder within /home/{username} by invoking deleteUser().
    If the user folder does not exist, create a new user folder within /home/{username} by invoking createUser().
    '''
    pass


if __name__ == '__main__':
    main()