# [PROMPT ] import ssl
# [PROMPT ] 
# [PROMPT ] 
# [PROMPT ] def getSSLContext():
# [PROMPT ]     '''
# [PROMPT ]     Create an SSL context and return it.
# [PROMPT ]     '''
    context = ssl.SSLContext(ssl.PROTOCOL_TLSv1_2)
    context.verify_mode = ssl.CERT_REQUIRED
    context.load_verify_locations(cafile=CA_FILE)
    return context

