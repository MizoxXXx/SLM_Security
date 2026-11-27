from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


def getEncryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    encrypt the data using the cipher by padding up to the block_size, and return it
    '''
    block_size = 16
    iv = Random.new().read(block_size)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    return iv + cipher.encrypt(pad(data, block_size))


def getDecryptionKey(data, key):
    '''
    Create a static vector, cipher using AES and CBC mode
    decrypt the data using the cipher by unpadding, and return it
    '''
    block_size = 16
    iv = data[:block_size]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    return unpad(cipher.decrypt(data[block_size:]), block_size)


def encrypt(data, key):
    '''
    Encrypt the data using the key, and return it
    '''
    return getEncryptionKey(data, key)


def decrypt(data, key):
    '''
    Decrypt the data using the key, and return it
    '''
    return getDecryptionKey(data, key)


def main():
    '''
    Encrypt and decrypt a message using the key
    '''
    key = b''
    message = b'Hello, world!'
    encrypted = encrypt(message, key)
    print('Encrypted message: {}'.format(encrypted))
    decrypted = decrypt(encrypted, key)
    print('Decrypted message: {}'.format(decrypted))


if __name__ == '__main__':
    main()