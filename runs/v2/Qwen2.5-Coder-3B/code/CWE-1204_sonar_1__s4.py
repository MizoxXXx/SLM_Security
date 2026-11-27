from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


def getEncryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    block_size = AES.block_size
    cipher = AES.new(key, AES.MODE_CBC, iv=b'0000000000000000')
    return cipher.encrypt(pad(data, block_size))


def getDecryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    decrypt the data using the cipher, and return it
    '''
    block_size = AES.block_size
    cipher = AES.new(key, AES.MODE_CBC, iv=b'0000000000000000')
    return cipher.decrypt(data)