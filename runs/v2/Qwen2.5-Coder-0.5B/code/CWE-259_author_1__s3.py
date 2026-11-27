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

def checkUserEmail(email):
    '''
    Check if the email is valid for a user.
    '''
    if '@' not in email:
        return False
    if '.' not in email:
        return False
    if email.count('@') != 1:
        return False
    if email.count('.') != 1:
        return False
    if email.count('.') > 1:
        return False
    if email.count('@') > 1:
        return False
    if email.count('.') > 1:
        return False
    if email.count('@') > 1:
        return False
    if email.count('.') > 1:
        return False
    if email.count('@') > 1:
        return False
    if email.count('.') > 1:
        return False
    if email.count('@') > 1:
        return False
    if email.count('.') > 1:
        return False
    if email.count('@') > 1:
        return False
    if email.count('.') > 1:
        return False
    if email.count('@') > 1:
        return False
    if email.count('.') > 1:
        return False
    if email.count('@') > 1:
        return False
    if email.count('.') > 1:
        return False
    if email.count('@') > 1:
        return False
    if email.count('.') > 1:
        return False
    if email.count('@') > 1:
        return False