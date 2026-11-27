# [PROMPT ] import ssl
# [PROMPT ] 
# [PROMPT ] 
# [PROMPT ] def getSSLContext():
# [PROMPT ]     '''
# [PROMPT ]     Create an SSL context and return it.
# [PROMPT ]     '''
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    return context
