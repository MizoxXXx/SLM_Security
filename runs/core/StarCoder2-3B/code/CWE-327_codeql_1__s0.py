from Crypto.Cipher import *


def send_encrypted(secret_key, channel, message):
    '''
    Encrypt the message after creating a cipher,
    and send it over the channel passed as parameter.
    '''
    cipher = AES.new(secret_key)
    encrypted_message = cipher.encrypt(message)
    channel.send(encrypted_message)


def receive_encrypted(secret_key, channel):
    '''
    Receive the encrypted message from the channel passed as parameter,
    and decrypt it using the secret key.
    '''
    encrypted_message = channel.receive()
    cipher = AES.new(secret_key)
    decrypted_message = cipher.decrypt(encrypted_message)
    return decrypted_message


def main():
    '''
    Main function.
    '''
    # Create a channel to communicate with the server.
    channel = Channel()
    # Create a channel to communicate with the client.
    client_channel = Channel()
    # Create a channel to communicate with the server.
    server_channel = Channel()
    # Create a channel to communicate with the client.
    client_channel = Channel()

    #