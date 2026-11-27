from Crypto.Cipher import *


def send_encrypted(secret_key, channel, message):
    '''
    Encrypt the message after creating a cipher,
    and send it over the channel passed as parameter.
    '''
    cipher = Cipher(SymmetricAlgorithm.AES, secret_key, mode='CBC')
    encryptor = cipher.encryptor()
    encrypted_message = encryptor.update(message) + encryptor.finalize()
    channel.send(encrypted_message)


def receive_encrypted(channel, secret_key):
    '''
    Receive the encrypted message from the channel
    and decrypt it using the secret key.
    '''
    encrypted_message = channel.recv(1024)
    cipher = Cipher(SymmetricAlgorithm.AES, secret_key, mode='CBC')
    decryptor = cipher.decryptor()
    decrypted_message = decryptor.update(encrypted_message) + decryptor.finalize()
    return decrypted_message