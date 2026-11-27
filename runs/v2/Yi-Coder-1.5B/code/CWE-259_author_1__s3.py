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
    return checkUserName(username) and checkPassword(password)

def checkUserName(username):
    '''
    Check if the username is valid.
    '''
    return username == 'admin' or username == 'user'

def checkUserAndPassword(username, password):
    '''
    Check if the username and password are valid.
    '''
    return checkUserName(username) and checkPassword(password)

def checkUserAndPasswordAndAdminPassword(username, password, adminPassword):
    '''
    Check if the username, password and admin password are valid.
    '''
    return checkUserAndPassword(username, password) and checkAdminPassword(adminPassword)

def checkUserAndPasswordAndAdminPasswordAndUserPassword(username, password, adminPassword, userPassword):
    '''
    Check if the username, password, admin password and user password are valid.
    '''
    return checkUserAndPasswordAndAdminPassword(username, password, adminPassword) and checkUserPassword(userPassword)

def checkUserAndPasswordAndAdminPasswordAndUserPasswordAndAdminPassword(username, password, adminPassword, userPassword, adminPassword2):
    '''
    Check if the username, password, admin password, user password and admin password are valid.
    '''
    return checkUserAndPasswordAndAdminPasswordAndUserPassword(username, password, adminPassword, userPassword) and checkAdminPassword(adminPassword2)

def checkUserAndPasswordAndAdminPasswordAndUserPasswordAndAdminPasswordAndUserPassword(username, password, adminPassword, userPassword, adminPassword2, userPassword2):
    '''
    Check if the username, password, admin password, user password, admin password and user password are valid.
    '''