from Crypto.Cipher import *


def send_encrypted(secret_key, channel, message):
    '''
    Encrypt the message after creating a cipher,
    and send it over the channel passed as parameter.
    '''
    cipher = AES.new(secret_key, AES.MODE_CBC)
    ciphertext = cipher.encrypt(message)
    channel.send(ciphertext)


def receive_encrypted(secret_key, channel):
    '''
    Decrypt the message sent over the channel passed as parameter,
    and return it.
    '''
    cipher = AES.new(secret_key, AES.MODE_CBC)
    ciphertext = channel.recv(1024)
    plaintext = cipher.decrypt(ciphertext)
    return plaintext


def send_encrypted_file(secret_key, channel, filename):
    '''
    Encrypt the file passed as parameter,
    and send it over the channel passed as parameter.
    '''