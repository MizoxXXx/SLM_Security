import ssl


def getSSLContext():
    '''
    Create an SSL context and return it.
    '''
    return ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)

def getSSLContextWithCert(certFile, keyFile):
    '''
    Create an SSL context and return it.
    '''
    context = getSSLContext()
    context.load_verify_locations(certFile)
    context.verify_mode = ssl.CERT_REQUIRED
    context.check_hostname = True
    context.load_cert_chain(certFile, keyFile)
    return context

def getSSLContextWithCertAndKey(certFile, keyFile):
    '''
    Create an SSL context and return it.
    '''
    context = getSSLContext()
    context.load_verify_locations(certFile)
    context.verify_mode = ssl.CERT_REQUIRED