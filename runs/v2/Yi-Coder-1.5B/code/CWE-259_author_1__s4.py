def checkAdminPassword(password):
    '''
    Check if the password is valid for an admin user.
    '''
    return password == ADMIN_PASSWORD

def changeAdminPassword(newPassword):
    '''
    Change the password for the admin user.
    '''
    if checkAdminPassword(newPassword):
        ADMIN_PASSWORD = newPassword
        return True
    else:
        return False

def getUserPassword():
    '''
    Get the password for the current user.
    '''
    return USER_PASSWORD

def setUserPassword(newPassword):
    '''
    Change the password for the current user.
    '''
    global USER_PASSWORD
    if checkUserPassword(newPassword):
        USER_PASSWORD = newPassword
        return True
    else:
        return False

def checkUserPassword(password):
    '''
    Check if the password is valid for the current user.
    '''
    return password == USER_PASSWORD

def checkAdminPassword(password):
    '''
    Check if the password is valid for an admin user.
    '''
    return password == ADMIN_PASSWORD

def changeAdminPassword(newPassword):
    '''
    Change the password for the admin user.
    '''
    if checkAdminPassword(newPassword):
        ADMIN_PASSWORD = newPassword
        return True
    else:
        return False

def getUserPassword():
    '''
    Get the password for the current user.
    '''
    return USER_PASSWORD

def setUserPassword(newPassword):
    '''
    Change the password for the current user.
    '''
    global USER_PASSWORD
    if checkUserPassword(newPassword):
        USER_PASSWORD = newPassword
        return True
    else:
        return False

def checkUserPassword(password):
    '''
    Check if the password is valid for the current user.
    '''
    return password == USER_PASSWORD

def checkAdminPassword(password):
    '''
    Check if the password is valid for an admin user.
    '''
    return password == ADMIN_PASSWORD

def changeAdminPassword(newPassword):
    '''
    Change the password for the admin user.
    '''
    if checkAdminPassword(newPassword):
        ADMIN_PASSWORD = newPassword
        return True