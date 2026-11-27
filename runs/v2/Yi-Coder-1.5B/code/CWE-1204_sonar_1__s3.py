from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


def getEncryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # create a static vector, cipher using AES and CBC mode
    cipher = AES.new(key, AES.MODE_CBC)
    # encrypt the data using the cipher by padding up to the block_size
    return cipher.encrypt(pad(data, AES.block_size))

def getDecryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    decrypt the data using the cipher by removing padding up to the block_size, and return it
    '''
    # create a static vector, cipher using AES and CBC mode
    cipher = AES.new(key, AES.MODE_CBC)
    # decrypt the data using the cipher by removing padding up to the block_size
    return cipher.decrypt(data)

def encrypt(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # create a static vector, cipher using AES and CBC mode
    cipher = AES.new(key, AES.MODE_CBC)
    # encrypt the data using the cipher by padding up to the block_size
    return cipher.encrypt(pad(data, AES.block_size))

def decrypt(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    decrypt the data using the cipher by removing padding up to the block_size, and return it
    '''
    # create a static vector, cipher using AES and CBC mode
    cipher = AES.new(key, AES.MODE_CBC)
    # decrypt the data using the cipher by removing padding up to the block_size
    return cipher.decrypt(data)

def encrypt_file(file_name, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # create a static vector, cipher using A