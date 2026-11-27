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

def checkPasswordValidity(password):
    '''
    Check if the password is valid.
    '''
    return checkPassword(password)

def checkPasswordValidityAndUser(password, user):
    '''
    Check if the password is valid and the user is valid.
    '''
    return checkPasswordValidity(password) and checkUser(user)

def checkPasswordValidityAndUserAndAdmin(password, user, admin):
    '''
    Check if the password is valid, the user is valid and the admin is valid.
    '''
    return checkPasswordValidity(password) and checkUser(user) and checkAdmin(admin)

def checkPasswordValidityAndUserAndAdminAndUser(password, user, admin, user2):
    '''
    Check if the password is valid, the user is valid, the admin is valid and the user2 is valid.
    '''
    return checkPasswordValidity(password) and checkUser(user) and checkAdmin(admin) and checkUser(user2)

def checkPasswordValidityAndUserAndAdminAndUserAndAdmin(password, user, admin, user2, admin2):
    '''
    Check if the password is valid, the user is valid, the admin is valid, the user2 is valid and the admin2 is valid.
    '''
    return checkPasswordValidity(password) and checkUser(user) and checkAdmin(admin) and checkUser(user2) and checkAdmin(admin2)

def checkPasswordValidityAndUserAndAdminAndUserAndAdminAndUser(password, user, admin, user2, admin2, user3):
    '''
    Check if the password is valid, the user is valid, the admin is valid, the user2 is valid, the admin2 is valid and the user3 is valid.
    '''
    return checkPasswordValidity(password) and checkUser(user) and checkAdmin(admin)