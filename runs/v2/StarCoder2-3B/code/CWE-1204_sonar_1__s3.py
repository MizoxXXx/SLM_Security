from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


def getEncryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # create a static vector
    iv = b'0000000000000000'
    # create a cipher using AES and CBC mode
    cipher = AES.new(key, AES.MODE_CBC, iv)
    # encrypt the data using the cipher by padding up to the block_size, and return it
    return cipher.encrypt(pad(data, AES.block_size))


def getDecryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    decrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # create a static vector
    iv = b'0000000000000000'
    # create a cipher using AES and CBC mode
    cipher = AES.new(key, AES.MODE_CBC, iv)
    # decrypt the data using the cipher by padding up to the block_size, and return it
    return cipher.decrypt(data)


def encrypt(data, key):
    '''
    Encrypt the data using the key
    '''
    return getEncryptionKey(data, key)


def decrypt(data, key):
    '''
    Decrypt the data using the key
    '''
    return getDecryptionKey(data, key)


def main():
    '''
    Test the encryption and decryption functions
    '''
    # create a key
    key = b''
    # create a data
    data = b'This is a test'
    # encrypt the data
    encrypted_data = encrypt(data, key)
    # decrypt the data
    decrypted_data = decrypt(encrypted_data, key)
    # print the encrypted data
    print(encrypted_data)
    # print the decrypted data
    print(decrypted_data)


if __name__ == '__main__':
    main()