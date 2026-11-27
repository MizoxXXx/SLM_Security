def checkAdminPassword(password):
    '''
    Check if the password is valid for an admin user.
    '''
    if len(password) < 8:
        return False
    if not any(char.isdigit() for char in password):
        return False
    if not any(char.isupper() for char in password):
        return False
    if not any(char.islower() for char in password):
        return False
    return True

def checkUserPassword(password):
    '''
    Check if the password is valid for a regular user.
    '''
    if len(password) < 6:
        return False
    if not any(char.isdigit() for char in password):
        return False
    if not any(char.isupper() for char in password):
        return False
    if not any(char.islower() for char in password):
        return False
    return True

def checkPassword(password):
    '''
    Check if the password is valid for any user.
    '''
    if len(password) < 6:
        return False