from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


def getEncryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # create a static vector
    static_vector = b'12345678901234567890123456789012'

    # create a cipher object
    cipher = AES.new(key, AES.MODE_CBC, static_vector)

    # pad the data
    padded_data = pad(data, AES.block_size)

    # encrypt the data
    encrypted_data = cipher.encrypt(padded_data)

    return encrypted_data


def decryptData(encrypted_data, key):
    '''
    Decrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # create a cipher object
    cipher = AES.new(key, AES.MODE_CBC, static_vector)

    # decrypt the data
    decrypted_data = cipher.decrypt(encrypted_data)

    # remove padding
    unpadded_data = decrypted_data.rstrip(b'\0')

    return unpadded_data