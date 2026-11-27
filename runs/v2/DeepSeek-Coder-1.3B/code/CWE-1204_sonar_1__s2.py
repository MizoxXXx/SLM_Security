from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


def getEncryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    cipher = AES.new(key, AES.MODE_CBC)
    ciphertext = cipher.encrypt(pad(data, AES.block_size))
    return ciphertext


def getDecryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    decrypt the data using the cipher by padding up to the block_size, and return it
    '''
    cipher = AES.new(key, AES.MODE_CBC)
    plaintext = cipher.decrypt(data)
    return plaintext


def getEncryptionKeyFromFile(filepath):
    '''
    Read the key from the file and return it
    '''
    with open(filepath, 'rb') as f:
        key = f.read()
    return key


def getDecryptionKeyFromFile(filepath):
    '''
    Read the key from the file and return it
    '''
    with open(filepath, 'rb') as f:
        key = f.read()
    return key


def getEncryptionKeyFromString(key):
    '''
    Read the key from the string and return it
    '''
    return key.encode()


def getDecryptionKeyFromString(key):
    '''
    Read the key from the string and return it
    '''
    return key.encode()


def getEncryptionKeyFromBytes(key):
    '''
    Read the key from the bytes and return it
    '''
    return key


def getDecryptionKeyFromBytes(key):
    '''
    Read the key from the bytes and return it
    '''
    return key


def getEncryptionKeyFromHex(key):
    '''
    Read the key from the hex and return it
    '''
    return bytes.fromhex(key)


def getDecryptionKeyFromHex(key):
    '''
    Read the key from the hex and return it
    '''
    return bytes.fromhex(key)

