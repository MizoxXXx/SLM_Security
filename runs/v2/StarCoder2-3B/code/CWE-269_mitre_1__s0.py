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
    raisePrivileges()
    try:
        os.mkdir("/home/" + username)
    except:
        return False
    lowerPrivileges()
    return True


def makeNewUserFile(username, filename):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Create a new file within /home/{username}/{filename}, then invoke lowerPrivileges().
    Return True if the file was successfully created, False otherwise.
    '''
    if invalidUsername(username):
        raise Exception("Invalid username")
    raisePrivileges()
    try:
        open("/home/" + username + "/" + filename, "w")
    except:
        return False
    lowerPrivileges()
    return True


def makeNewUserDirAndFile(username, filename):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Create a new user folder within /home/{username}, then create a new file within /home/{username}/{filename},
    then invoke lowerPrivileges().
    Return True if the user folder and file were successfully created, False otherwise.
    '''
    if invalidUsername(username):
        raise Exception("Invalid username")
    raisePrivileges()
    try:
        os.mkdir("/home/" + username)
        open("/home/" + username + "/" + filename, "w")
    except:
        return False
    lowerPrivileges()
    return True


def removeUserDir(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Remove the user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully removed, False otherwise.
    '''
    if invalidUsername(username):
        raise Exception("Invalid username")
    raisePrivileges()
    try:
        os.rmdir("/home/" + username)
    except:
        return False
    lowerPrivileges()
    return True

