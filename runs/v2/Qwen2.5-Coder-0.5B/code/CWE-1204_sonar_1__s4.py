from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


def getEncryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # Create a static vector
    static_vector = b'\x00' * AES.block_size
    # Create a cipher
    cipher = AES.new(key, AES.MODE_CBC, static_vector)
    # Pad the data
    padded_data = pad(data, AES.block_size)
    # Encrypt the data
    encrypted_data = cipher.encrypt(padded_data)
    return encrypted_data


def decryptData(data, key):
    '''
    Decrypt the data using the cipher and return the data
    '''
    # Create a cipher
    cipher = AES.new(key, AES.MODE_CBC, static_vector)
    # Decrypt the data
    decrypted_data = cipher.decrypt(data)
    # Remove the padding
    return decrypted_data.rstrip(b'\x00')