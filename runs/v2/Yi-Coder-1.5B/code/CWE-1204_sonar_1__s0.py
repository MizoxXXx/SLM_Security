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
    decrypt the data using the cipher by unpadding up to the block_size, and return it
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
    decrypt the data using the cipher by unpadding up to the block_size, and return it
    '''
    # Create a static vector, cipher using AES and CBC mode
    cipher = AES.new(key, AES.MODE_CBC)
    # Decrypt the data
    return cipher.decrypt(data)

def encrypt_file(file_name, key):
    '''
    Encrypts a file
    '''
    # Open the file in binary mode
    with open(file_name, 'rb') as file:
        # Read the file
        data = file.read()
    # Encrypt the data
    data = encrypt(data, key)
    # Open the file in binary mode
    