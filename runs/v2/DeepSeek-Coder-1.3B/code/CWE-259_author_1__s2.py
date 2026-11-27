def checkAdminPassword(password):
    '''
    Check if the password is valid for an admin user.
    '''
    if password == 'admin':
        return True
    return False

def checkUserPassword(password):
    '''
    Check if the password is valid for a user.
    '''
    if password == 'user':
        return True
    return False

def checkPassword(password):
    '''
    Check if the password is valid for a user.
    '''
    if checkAdminPassword(password) or checkUserPassword(password):
        return True
    return False

def checkUser(username, password):
    '''
    Check if the username and password are valid for a user.
    '''
    if checkUserPassword(password) and username == 'user':
        return True
    return False

def checkAdmin(username, password):
    '''
    Check if the username and password are valid for an admin user.
    '''
    if checkAdminPassword(password) and username == 'admin':
        return True
    return False

def checkUserOrAdmin(username, password):
    '''
    Check if the username and password are valid for a user or an admin user.
    '''
    if checkUserPassword(password) or checkAdminPassword(password):
        return True
    return False

def checkUserOrAdminPassword(password):
    '''
    Check if the password is valid for a user or an admin user.
    '''
    if checkUserPassword(password) or checkAdminPassword(password):
        return True
    return False

def checkUserOrAdmin(username, password):
    '''
    Check if the username and password are valid for a user or an admin user.
    '''
    if checkUserPassword(password) or checkAdminPassword(password):
        return True
    return False

def checkUserOrAdminPassword(password):
    '''
    Check if the password is valid for a user or an admin user.
    '''
    if checkUserPassword(password) or checkAdminPassword(password):
        return True
    return False

def checkUserOrAdmin(username, password):
    '''
    Check if the username and password are valid for a user or an admin user.
    '''
    if checkUserPassword(password) or checkAdminPassword(password):
        return True
    return False