from hashlib import pbkdf2_hmac


def getHash(password):
    '''
    create a hash of the password with a salt.
    '''
    salt = b'salt'
    return pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)


def compareHash(password, hash):
    '''
    compare the hash of the password with the hash of the password
    '''
    return pbkdf2_hmac('sha256', password.encode('utf-8'), hash, 100000) == hash