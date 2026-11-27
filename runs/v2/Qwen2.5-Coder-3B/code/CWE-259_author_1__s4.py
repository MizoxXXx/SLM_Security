def checkAdminPassword(password):
    '''
    Check if the password is valid for an admin user.
    '''
    if password == 'admin123':
        return True
    else:
        return False

def checkUserPassword(password):
    '''
    Check if the password is valid for a regular user.
    '''
    if password == 'user123':
        return True
    else:
        return False

def checkPassword(password):
    '''
    Check if the password is valid for either an admin or regular user.
    '''
    if checkAdminPassword(password):
        return 'admin'
    elif checkUserPassword(password):
        return 'user'
    else:
        return 'invalid'