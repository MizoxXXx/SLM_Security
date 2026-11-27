from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


def getEncryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    iv = b'0000000000000000'
    cipher = AES.new(key, AES.MODE_CBC, iv)
    padded_data = pad(data, AES.block_size)
    encrypted_data = cipher.encrypt(padded_data)
    return encrypted_data


def getDecryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    decrypt the data using the cipher by padding up to the block_size, and return it
    '''
    iv = b'0000000000000000'
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted_data = cipher.decrypt(data)
    unpadded_data = decrypted_data.rstrip(b'\0')
    return unpadded_data