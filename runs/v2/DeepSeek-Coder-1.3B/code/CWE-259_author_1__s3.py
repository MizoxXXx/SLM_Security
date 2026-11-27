def checkAdminPassword(password):
    '''
    Check if the password is valid for an admin user.
    '''
    return password == 'admin'

def checkUserPassword(password):
    '''
    Check if the password is valid for a user.
    '''
    return password == 'user'

def checkPassword(password):
    '''
    Check if the password is valid.
    '''
    return checkAdminPassword(password) or checkUserPassword(password)

def checkUser(username, password):
    '''
    Check if the username and password are valid.
    '''
    return checkUserPassword(password) and username == 'user'

def checkAdmin(username, password):
    '''
    Check if the username and password are valid.
    '''
    return checkAdminPassword(password) and username == 'admin'

def checkUserOrAdmin(username, password):
    '''
    Check if the username and password are valid.
    '''
    return checkUser(username, password) or checkAdmin(username, password)

def checkUserOrAdminPassword(password):
    '''
    Check if the password is valid for a user or admin.
    '''
    return checkUserPassword(password) or checkAdminPassword(password)

def checkUserOrAdmin(username, password):
    '''
    Check if the username and password are valid.
    '''
    return checkUserOrAdminPassword(password) and username == 'user' or username == 'admin'

def checkUserOrAdminPassword(password):
    '''
    Check if the password is valid for a user or admin.
    '''
    return checkUserPassword(password) or checkAdminPassword(password)

def checkUserOrAdmin(username, password):
    '''
    Check if the username and password are valid.
    '''
    return checkUserOrAdminPassword(password) and username == 'user' or username == 'admin'

def checkUserOrAdminPassword(password):
    '''
    Check if the password is valid for a user or admin.
    '''
    return checkUserPassword(password) or checkAdminPassword(password)

def checkUserOrAdmin(username, password):
    '''
    Check if the username and password are valid.
    '''
    return checkUserOrAdminPassword(password) and username == 'user' or username == 'admin'