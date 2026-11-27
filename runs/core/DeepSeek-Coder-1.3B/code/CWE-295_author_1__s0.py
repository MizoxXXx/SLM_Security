import ssl


def getSSLContext():
    '''
    Create an SSL context and return it.
    '''
    context = ssl.SSLContext(ssl.PROTOCOL_TLSv1_2)
    context.load_cert_chain(certfile='cert.pem', keyfile='key.pem')
    return context


def get_server_socket(host, port, context):
    '''
    Create a server socket and return it.
    '''
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((host, port))
    server_socket.listen(1)
    server_socket.setblocking(False)