def checkAdminPassword(password):
    '''
    Check if the password is valid for an admin user.
    '''
    if password == config.ADMIN_PASSWORD:
        return True
    else:
        return False


def checkUserPassword(password):
    '''
    Check if the password is valid for a user.
    '''
    if password == config.USER_PASSWORD:
        return True
    else:
        return False


def checkUser(username, password):
    '''
    Check if the username and password are valid for a user.
    '''
    if username == config.USER_USERNAME and checkUserPassword(password):
        return True
    else:
        return False


def checkAdmin(username, password):
    '''
    Check if the username and password are valid for an admin user.
    '''
    if username == config.ADMIN_USERNAME and checkAdminPassword(password):
        return