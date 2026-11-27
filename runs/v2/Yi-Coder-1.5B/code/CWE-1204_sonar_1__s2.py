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
    decrypt the data using the cipher by unpadding up to the block_size, and return it
    '''
    cipher = AES.new(key, AES.MODE_CBC)
    return cipher.decrypt(data)

def encrypt(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    cipher = AES.new(key, AES.MODE_CBC)
    return cipher.encrypt(pad(data, AES.block_size))

def decrypt(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    decrypt the data using the cipher by unpadding up to the block_size, and return it
    '''
    cipher = AES.new(key, AES.MODE_CBC)
    return cipher.decrypt(data)

def encrypt_file(file_name, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    cipher = AES.new(key, AES.MODE_CBC)
    with open(file_name, 'rb') as in_file:
        with open(file_name + '.enc', 'wb') as out_file:
            out_file.write(cipher.encrypt(pad(in_file.read(), AES.block_size)))

def decrypt_file(file_name, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    decrypt the data using the cipher by unpadding up to the block_size, and return it
    '''