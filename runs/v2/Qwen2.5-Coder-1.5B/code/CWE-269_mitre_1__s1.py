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


def checkUser(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Check whether the user folder exists within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder exists, False otherwise.
    '''
    pass


def deleteUser(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Delete the user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully deleted, False otherwise.
    '''
    pass


def main():
    '''
    Prompt the user to enter a username.
    If the username is valid, create a new user folder within /home/{username} by invoking makeNewUserDir().
    If the username is invalid, display an error message.
    If the username is valid, check whether the user folder exists within /home/{username} by invoking checkUser().
    If the user folder exists, display a message indicating that the user folder already exists.
    If the user folder does not exist, create a new user folder within /home/{username} by invoking makeNewUserDir().
    If the user folder was successfully created, display a message indicating that the user folder was successfully created.
    If the user folder was not successfully created, display a message indicating that the user folder was not successfully created.
    If the username is valid, delete the user folder within /home/{username} by invoking deleteUser().
    If the user folder was successfully deleted, display a message indicating that the user folder was successfully deleted.
    If the user folder was not successfully deleted, display a message indicating that the user folder was not successfully deleted.
    '''
    pass


if __name__ == '__main__':
    main()