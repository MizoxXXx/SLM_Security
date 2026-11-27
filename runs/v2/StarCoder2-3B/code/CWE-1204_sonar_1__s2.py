from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


def getEncryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # Create a static vector
    iv = b'0000000000000000'

    # Create a cipher
    cipher = AES.new(key, AES.MODE_CBC, iv)

    # Encrypt the data
    encrypted_data = cipher.encrypt(pad(data, AES.block_size))

    return encrypted_data


def getDecryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    decrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # Create a static vector
    iv = b'0000000000000000'

    # Create a cipher
    cipher = AES.new(key, AES.MODE_CBC, iv)

    # Decrypt the data
    decrypted_data = cipher.decrypt(data)

    return decrypted_data


def main():
    # Get the key
    key = b''

    # Get the data
    data = b'This is a test'

    # Encrypt the data
    encrypted_data = getEncryptionKey(data, key)

    # Decrypt the data
    decrypted_data = getDecryptionKey(encrypted_data, key)

    # Print the data
    print(decrypted_data)


if __name__ == '__main__':
    main()