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
    decrypt the data using the cipher by padding up to the block_size, and return it
    '''
    cipher = AES.new(key, AES.MODE_CBC)
    return cipher.decrypt(pad(data, AES.block_size))


def getEncryptionKeyFromFile(filePath):
    '''
    Read the key from the file
    '''
    with open(filePath, 'rb') as f:
        return f.read()


def getDecryptionKeyFromFile(filePath):
    '''
    Read the key from the file
    '''
    with open(filePath, 'rb') as f:
        return f.read()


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


def encryptFile(filePath, key):
    '''
    Encrypt the data in the file using the key
    '''
    with open(filePath, 'rb') as f:
        data = f.read()
        encryptedData = encrypt(data, key)
        with open(filePath, 'wb') as f:
            f.write(encryptedData)


def decryptFile(filePath, key):
    '''
    Decrypt the data in the file using the key
    '''
    with open(filePath, 'rb') as f:
        data = f.read()
        decryptedData = decrypt(data, key)
        with open(filePath, 'wb') as f:
            f.write(decryptedData)

