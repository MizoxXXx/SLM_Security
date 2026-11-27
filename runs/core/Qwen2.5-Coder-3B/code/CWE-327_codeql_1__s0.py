from Crypto.Cipher import *


def send_encrypted(secret_key, channel, message):
    '''
    Encrypt the message after creating a cipher,
    and send it over the channel passed as parameter.
    '''
    cipher = AES.new(secret_key, AES.MODE_ECB)
    encrypted_message = cipher.encrypt(message)
    channel.send(encrypted_message)


def receive_encrypted(secret_key, channel):
    '''
    Receive a message over the channel passed as parameter,
    decrypt it using the secret key, and return the decrypted message.
    '''
    encrypted_message = channel.recv()
    cipher = AES.new(secret_key, AES.MODE_ECB)
    decrypted_message = cipher.decrypt(encrypted_message)
    return decrypted_message