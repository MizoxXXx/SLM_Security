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
        raise Exception("Invalid username")
    else:
        raisePrivileges()
    return True


def makeNewUserDirIfNotExist(username):
    '''
    Check whether the username is valid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Create a new user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully created, False otherwise.
    '''
    if invalidUsername(username):
        raise Exception("Invalid username")
    else:
        raisePrivileges()
    if not os.path.exists("/home/" + username):
        os.mkdir("/home/" + username)
    lowerPrivileges()
    return True


def makeNewUserDirIfNotExistAndCreateIfNotExist(username):
    '''
    Check whether the username is valid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Create a new user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully created, False otherwise.
    '''
    if invalidUsername(username):
        raise Exception("Invalid username")
    else:
        raisePrivileges()
    if not os.path.exists("/home/" + username):
        os.mkdir("/home/" + username)
    lowerPrivileges()
    return True


def makeNewUserDirIfNotExistAndCreateIfNotExistAndMakeNewUserDir(username):
    '''
    Check whether the username is valid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Create a new user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully created, False otherwise.
    '''
    if invalidUsername(username):
        raise Exception("Invalid username")
    else:
        raisePrivileges()
    if not os.path.exists("/home/" + username):
        os.mkdir("/home/" + username)
    lowerPrivileges()
    return True