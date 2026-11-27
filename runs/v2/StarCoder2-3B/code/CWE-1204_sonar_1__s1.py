from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


def getEncryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # Create a static vector
    iv = b'0000000000000000'
    # Create a cipher using AES and CBC mode
    cipher = AES.new(key, AES.MODE_CBC, iv)
    # Encrypt the data using the cipher by padding up to the block_size, and return it
    return cipher.encrypt(pad(data, AES.block_size))


def getDecryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    decrypt the data using the cipher by padding up to the block_size, and return it
    '''
    # Create a static vector
    iv = b'0000000000000000'
    # Create a cipher using AES and CBC mode
    cipher = AES.new(key, AES.MODE_CBC, iv)
    # Decrypt the data using the cipher by padding up to the block_size, and return it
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
    Main function to test the encryption and decryption
    '''
    # Create a key
    key = b''
    # Create a data to encrypt
    data = b'This is a test'
    # Encrypt the data using the key
    encrypted_data = encrypt(data, key)
    # Decrypt the data using the key
    decrypted_data = decrypt(encrypted_data, key)
    # Print the encrypted data
    print(encrypted_data)
    # Print the decrypted data
    print(decrypted_data)


if __name__ == '__main__':
    main()