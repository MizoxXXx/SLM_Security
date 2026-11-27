from Crypto.Cipher import *


def send_encrypted(secret_key, channel, message):
    '''
    Encrypt the message after creating a cipher,
    and send it over the channel passed as parameter.
    '''
    cipher = AES.new(secret_key, AES.MODE_EAX)
    nonce = cipher.nonce
    ciphertext, tag = cipher.encrypt_and_digest(message)
    channel.send(nonce + ciphertext + tag)

def receive_encrypted(secret_key, channel):
    '''
    Receive the encrypted message, decrypt it,
    and return it.
    '''
    nonce, ciphertext, tag = channel.recv(128)
    cipher = AES.new(secret_key, AES.MODE_EAX, nonce)
    plaintext = cipher.decrypt(ciphertext)
    try:
        cipher.verify(tag)
    except ValueError:
        raise ValueError('bad decryption')