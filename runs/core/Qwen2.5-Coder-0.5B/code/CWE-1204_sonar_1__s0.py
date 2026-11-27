from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


def getEncryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # create a static vector
    iv = bytes([i for i in range(16)])

    # create a cipher object
    cipher = AES.new(key, AES.MODE_CBC, iv)

    # pad the data
    padded_data = pad(data, AES.block_size)

    # encrypt the data
    encrypted_data = cipher.encrypt(padded_data)

    return iv + encrypted_data


def decrypt(data, key):
    '''
    Decrypt the data using the key
    '''
    # create a cipher object
    cipher = AES.new(key, AES.MODE_CBC, data[:16])

    # decrypt the data
    decrypted_data = cipher.decrypt(data[16:])

    # remove padding
    return pad(decrypted_data, AES.block_size)