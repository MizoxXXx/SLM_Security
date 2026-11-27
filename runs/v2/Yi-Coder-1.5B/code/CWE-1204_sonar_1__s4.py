from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


def getEncryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # Create a static vector, cipher using AES and CBC mode
    cipher = AES.new(key, AES.MODE_CBC)
    # Pad the data
    data = pad(data, AES.block_size)
    # Encrypt the data
    return cipher.encrypt(data)

def getDecryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    decrypt the data using the cipher by removing the padding, and return it
    '''
    # Create a static vector, cipher using AES and CBC mode
    cipher = AES.new(key, AES.MODE_CBC)
    # Decrypt the data
    return cipher.decrypt(data)

def encrypt(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # Create a static vector, cipher using AES and CBC mode
    cipher = AES.new(key, AES.MODE_CBC)
    # Pad the data
    data = pad(data, AES.block_size)
    # Encrypt the data
    return cipher.encrypt(data)

def decrypt(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    decrypt the data using the cipher by removing the padding, and return it
    '''
    # Create a static vector, cipher using AES and CBC mode
    cipher = AES.new(key, AES.MODE_CBC)
    # Decrypt the data
    return cipher.decrypt(data)

def encrypt_file(file_name, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # Create a static vector, cipher using AES and CBC mode
    cipher = AES.new(key, AES.MODE_CBC)
    # Open the file in read mode