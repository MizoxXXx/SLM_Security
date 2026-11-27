def checkAdminPassword(password):
    '''
    Check if the password is valid for an admin user.
    '''
    if password == 'admin':
        return True
    else:
        return False


def checkAdmin(username, password):
    '''
    Check if the username and password are valid for an admin user.
    '''
    if username == 'admin' and password == 'admin':
        return True
    else:
        return False


def checkUser(username, password):
    '''
    Check if the username and password are valid for a user.
    '''
    if username == 'user' and password == 'user':
        return True
    else:
        return False


def checkUserPassword(password):
    '''
    Check if the password is valid for a user.
    '''
    if password == 'user':
        return True
    else:
        return False


def checkUserName(username):
    '''
    Check if the username is valid for a user.
    '''
    if username == 'user':
        return True
    else:
        return False


def checkUserNamePassword(username, password):
    '''
    Check if the username and password are valid for a user.
    '''
    if username == 'user' and password == 'user':
        return True
    else:
        return False


def checkUserNamePasswordAdmin(username, password):
    '''
    Check if the username and password are valid for a user.
    '''
    if username == 'user' and password == 'user':
        return True
    elif username == 'admin' and password == 'admin':
        return True
    else:
        return False


def checkUserNamePasswordAdminPassword(username, password):
    '''
    Check if the username and password are valid for a user.
    '''
    if username == 'user' and password == 'user':
        return True
    elif username == 'admin' and password == 'admin':
        return True
    else:
        return False


def checkUserNamePasswordAdminPasswordUser(username, password):
    '''
    Check if the username and password are valid for a user.
    '''
    if username == 'user' and password == 'user':
        return True