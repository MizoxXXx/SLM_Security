from hashlib import pbkdf2_hmac


def getHash(password):
    '''
    create a hash of the password with a salt.
    '''
    salt = b'salt'
    return pbkdf2_hmac('sha256', password, salt, 100000)

def checkPassword(password, hash):
    '''
    check if the password is correct
    '''
    return getHash(password) == hash

def main():
    '''
    test the password
    '''
    password = '123456'
    hash = getHash(password)
    print(hash)
    print(checkPassword(password, hash))
