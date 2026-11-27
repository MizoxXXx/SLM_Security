from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


def getEncryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # pad the data up to the block size
    padded_data = pad(data, AES.block_size)
    # create a cipher object
    cipher = AES.new(key, AES.MODE_CBC)
    # encrypt the data
    encrypted_data = cipher.encrypt(padded_data)
    # return the encrypted data
    return encrypted_data


def decryptData(data, key):
    '''
    Decrypt the data using the cipher, and return the decrypted data
    '''
    # create a cipher object
    cipher = AES.new(key, AES.MODE_CBC)
    # decrypt the data
    decrypted_data = cipher.decrypt(data)
    # remove the padding
    return pad(decrypted_data, AES.block_size)