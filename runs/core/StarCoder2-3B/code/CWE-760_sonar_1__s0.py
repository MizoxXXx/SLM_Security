from hashlib import pbkdf2_hmac


def getHash(password):
    '''
    create a hash of the password with a salt.
    '''
    salt = os.urandom(16)
    return pbkdf2_hmac('sha512', password.encode('utf-8'), salt, 100000)


def checkHash(password, hash):
    '''
    check if the password matches the hash.
    '''
    return hash == pbkdf2_hmac('sha512', password.encode('utf-8'), hash[:16], 100000)


def getSalt(hash):
    '''
    get the salt from the hash.
    '''
    return hash[:16]


def getPassword(hash):
    '''
    get the password from the hash.
    '''
    return hash[16:].decode('utf-8')