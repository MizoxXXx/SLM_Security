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

def checkUser(user):
    '''
    Check if the user is valid.
    '''
    return user == 'admin' or user == 'user'

def checkUserAndPassword(user, password):
    '''
    Check if the user and password are valid.
    '''
    return checkUser(user) and checkPassword(password)

def checkUserAndPasswordAndAdmin(user, password, admin):
    '''
    Check if the user, password and admin are valid.
    '''
    return checkUserAndPassword(user, password) and checkAdmin(admin)

def checkUserAndPasswordAndAdminAndUser(user, password, admin, user2):
    '''
    Check if the user, password, admin and user2 are valid.
    '''
    return checkUserAndPasswordAndAdmin(user, password, admin) and checkUser(user2)

def checkUserAndPasswordAndAdminAndUserAndPassword(user, password, admin, user2, password2):
    '''
    Check if the user, password, admin, user2 and password2 are valid.
    '''
    return checkUserAndPasswordAndAdminAndUser(user, password, admin, user2) and checkPassword(password2)

def checkUserAndPasswordAndAdminAndUserAndPasswordAndAdmin(user, password, admin, user2, password2, admin2):
    '''
    Check if the user, password, admin, user2, password2 and admin2 are valid.
    '''
    return checkUserAndPasswordAndAdminAndUserAndPassword(user, password, admin, user2, password2) and checkAdmin(admin2)
