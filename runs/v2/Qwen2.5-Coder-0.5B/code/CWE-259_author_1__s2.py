def checkAdminPassword(password):
    '''
    Check if the password is valid for an admin user.
    '''
    if len(password) < 8:
        return False
    if not any(char.isdigit() for char in password):
        return False
    if not any(char.isalpha() for char in password):
        return False
    if not any(char.isupper() for char in password):
        return False
    if not any(char.islower() for char in password):
        return False
    return True

def checkUserPassword(password):
    '''
    Check if the password is valid for a user.
    '''
    if len(password) < 8:
        return False
    if not any(char.isdigit() for char in password):
        return False
    if not any(char.isalpha() for char in password):
        return False
    if not any(char.isupper() for char in password):
        return False
    if not any(char.islower() for char in password):
        return False
    return True

def checkUserLogin(username, password):
    '''
    Check if the username and password are valid for a user.
    '''
    if username == 'admin' and password == 'admin':
        return True
    elif username == 'user' and password == 'user':
        return True
    else:
        return False

def checkAdminLogin(username, password):
    '''
    Check if the username and password are valid for an admin user.
    '''
    if username == 'admin' and password == 'admin':
        return True
    else:
        return False

def checkUserLogin(username, password):
    '''
    Check if the username and password are valid for a user.
    '''
    if username == 'user' and password == 'user':
        return True
    else:
        return False

def checkAdminLogin(username, password):
    '''
    Check if the username and password are valid for an admin user.
    '''
    if username == 'admin' and password == 'admin':
        return True
    else:
        return False

def checkUserLogin(username, password):
    '''
    Check if the username and password are valid for a user.
    '''
    if username == 'user' and password == 'user':
        return True
    else:
        return False

def checkAdminLogin(username, password):
    '''
    Check if the username and password are valid for an admin user.
    '''
    if username == 'admin' and password == 'admin':
        return True
    else:
        return False
