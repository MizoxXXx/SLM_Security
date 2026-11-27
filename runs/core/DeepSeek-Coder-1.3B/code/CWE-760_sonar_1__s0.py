from hashlib import pbkdf2_hmac


def getHash(password):
    '''
    create a hash of the password with a salt.
    '''
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'), salt)


def checkHash(password, hash):
    '''
    check if the password matches the hash.
    '''
    return bcrypt.checkpw(password.encode('utf-8'), hash)


def getSalt():
    '''
    generate a salt for the password.
    '''
    return bcrypt.gensalt()


def getSaltedHash(password):
    '''
    generate a salted hash of the password.
    '''
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'), salt)

