from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


def getEncryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    cipher = AES.new(key, AES.MODE_CBC)
    cipher_text = cipher.encrypt(pad(data, AES.block_size))
    return cipher_text


def getDecryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    decrypt the data using the cipher by padding up to the block_size, and return it
    '''
    cipher = AES.new(key, AES.MODE_CBC)
    plain_text = cipher.decrypt(pad(data, AES.block_size))
    return plain_text


def getEncryptionKeyFromFile(file_name, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    with open(file_name, 'rb') as f:
        data = f.read()
    cipher = AES.new(key, AES.MODE_CBC)
    cipher_text = cipher.encrypt(pad(data, AES.block_size))
    return cipher_text


def getDecryptionKeyFromFile(file_name, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    decrypt the data using the cipher by padding up to the block_size, and return it
    '''
    with open(file_name, 'rb') as f:
        data = f.read()
    cipher = AES.new(key, AES.MODE_CBC)
    plain_text = cipher.decrypt(pad(data, AES.block_size))
    return plain_text


def getEncryptionKeyFromFileWithIV(file_name, key, iv):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    with open(file_name, 'rb') as f:
        data = f.read