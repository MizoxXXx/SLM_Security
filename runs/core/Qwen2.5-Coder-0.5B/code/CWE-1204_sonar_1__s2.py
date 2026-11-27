from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


def getEncryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # Create a static vector, cipher using AES and CBC mode
    cipher = AES.new(key, AES.MODE_CBC)
    # Encrypt the data using the cipher by padding up to the block_size, and return it
    return cipher.encrypt(pad(data, AES.block_size))


def getDecryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    decrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # Create a static vector, cipher using AES and CBC mode
    cipher = AES.new(key, AES.MODE_CBC)
    # Decrypt the data using the cipher by padding up to the block_size, and return it
    return cipher.decrypt(data)


def getEncryptionKeyFromFile(file_path, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # Create a static vector, cipher using AES and CBC mode
    cipher = AES.new(key, AES.MODE_CBC)
    # Encrypt the data using the cipher by padding up to the block_size, and return it
    return cipher.encrypt(pad(file.read(), AES.block_size))