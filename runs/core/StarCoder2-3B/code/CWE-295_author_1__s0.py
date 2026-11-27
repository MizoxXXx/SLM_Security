import ssl


def getSSLContext():
    '''
    Create an SSL context and return it.
    '''
    context = ssl.SSLContext(ssl.PROTOCOL_TLSv1_2)
    context.verify_mode = ssl.CERT_REQUIRED
    context.load_verify_locations(cafile=CA_FILE)
    return context


def get_cert_chain(host, port):
    '''
    Get the certificate chain for a host and port.
    '''
    context = getSSLContext()
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(10)
    sock.connect((host, port))
    sock.settimeout(None)
    ssl_sock = context.wrap_socket(sock, server_hostname=host)
    cert_chain = ssl_sock.getpeercert(binary_form=True)
    return cert_chain

