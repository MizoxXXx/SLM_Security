from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


def getEncryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    cipher = AES.new(key, AES.MODE_CBC)
    return cipher.encrypt(pad(data, AES.block_size))


def getDecryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    decrypt the data using the cipher by padding up to the block_size, and return it
    '''
    cipher = AES.new(key, AES.MODE_CBC)
    return cipher.decrypt(pad(data, AES.block_size))


def encrypt(data, key):
    '''
    Encrypt the data using the key
    '''
    return getEncryptionKey(data, key)


def decrypt(data, key):
    '''
    Decrypt the data using the key
    '''
    return getDecryptionKey(data, key)