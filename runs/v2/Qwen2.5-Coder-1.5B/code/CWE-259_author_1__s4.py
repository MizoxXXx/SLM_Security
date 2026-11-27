def checkAdminPassword(password):
    '''
    Check if the password is valid for an admin user.
    '''
    if password == 'admin':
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

def checkPassword(password):
    '''
    Check if the password is valid for a user or admin.
    '''
    if checkAdminPassword(password):
        return 'admin'
    elif checkUserPassword(password):
        return 'user'
    else:
        return 'invalid'