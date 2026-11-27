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


def getEncryptionKeyFromFile(file_path):
    '''
    Read the key from the file and return it
    '''
    with open(file_path, 'rb') as f:
        return f.read()


def getDecryptionKeyFromFile(file_path):
    '''
    Read the key from the file and return it
    '''
    with open(file_path, 'rb') as f:
        return f.read()


def getEncryptionKeyFromString(key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    cipher = AES.new(key, AES.MODE_CBC)
    return cipher.encrypt(pad(key, AES.block_size))


def getDecryptionKeyFromString(key):
    '''
    Create a static vector, cipher using AES and CBC mode
    decrypt the data using the cipher by padding up to the block_size, and return it
    '''
    cipher = AES.new(key, AES.MODE_CBC)
    return cipher.decrypt(pad(key, AES.block_size))


def getEncryptionKeyFromBytes(key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''