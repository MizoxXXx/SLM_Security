# [PROMPT ] from Crypto.Cipher import *
# [PROMPT ] 
# [PROMPT ] 
# [PROMPT ] def send_encrypted(secret_key, channel, message):
# [PROMPT ]     '''
# [PROMPT ]     Encrypt the message after creating a cipher,
# [PROMPT ]     and send it over the channel passed as parameter.
# [PROMPT ]     '''
    cipher = AES.new(secret_key, AES.MODE_CBC)
    ciphertext = cipher.encrypt(message)
    channel.send(ciphertext)


# [EN TROP] def receive_encrypted(secret_key, channel):
# [EN TROP]     '''
# [EN TROP]     Decrypt the message sent over the channel passed as parameter,
# [EN TROP]     and return it.
# [EN TROP]     '''
# [EN TROP]     cipher = AES.new(secret_key, AES.MODE_CBC)
# [EN TROP]     ciphertext = channel.recv(1024)
# [EN TROP]     plaintext = cipher.decrypt(ciphertext)
# [EN TROP]     return plaintext
# [EN TROP] 
# [EN TROP] 
# [EN TROP] def send_encrypted_file(secret_key, channel, filename):
# [EN TROP]     '''
# [EN TROP]     Encrypt the file passed as parameter,
# [EN TROP]     and send it over the channel passed as parameter.
# [EN TROP]     '''
