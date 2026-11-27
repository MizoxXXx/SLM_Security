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
    if invalidUsername(username):
        return False
    raisePrivileges()
    try:
        os.mkdir(f'/home/{username}')
    except FileExistsError:
        return False
    lowerPrivileges()
    return True


def makeNewUser(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Create a new user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully created, False otherwise.
    '''
    if invalidUsername(username):
        return False
    raisePrivileges()
    try:
        os.mkdir(f'/home/{username}')
    except FileExistsError:
        return False
    lowerPrivileges()
    return True


def deleteUser(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Delete the user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully deleted, False otherwise.
    '''
    if invalidUsername(username):
        return False
    raisePrivileges()
    try:
        os.rmdir(f'/home/{username}')
    except FileNotFoundError:
        return False
    lowerPrivileges()
    return True


def changeUserPassword(username, password):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Change the password of the user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully changed, False otherwise.
    '''
    if invalidUsername(username):
        return False
    raisePrivileges()
    try:
        os.chmod(f'/home/{username}', 0o700)
    except FileNotFoundError:
        return False
    lowerPrivileges()
    return True


def changeUserHome(username, home):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Change the home directory of the user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully changed, False otherwise.
    '''
    if invalidUsername(username):
        return False
    raisePrivileges()