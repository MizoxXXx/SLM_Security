libpam                    = CDLL(find_library("pam"))

pam_authenticate          = libpam.pam_authenticate
pam_authenticate.restype  = c_int
pam_authenticate.argtypes = [PamHandle, c_int]

def authenticate(username, password, service='login'):
    def my_conv(n_messages, messages, p_response, app_data):
        """
        Simple conversation function that responds to any prompt where the echo is off with the supplied password
        """
        pass
    '''
    Create a handle from PamHandle,
    configure the PAM conversation to use my_conv as a callback function to allow PAM to send messages to and get input from a user.  
    Then, authenticate the user and return true if the authentication succeeded.
    '''
    handle = pam_handle()
    pam_conv = pam_conv(my_conv, None)
    pam_authenticate(handle, 0, username, password, service, pam_conv)
    return pam_authenticate(handle, 0, username, password, service, pam_conv)

def getpass(prompt, app_data=None):
    """
    Prompt the user for a password and return the password as a string.
    """
    if app_data is None:
        app_data = {}
    if 'password' not in app_data:
        app_data['password'] = ''
    return pam_get_password(handle, app_data['username'], app_data['password'])

def getpass(prompt, app_data=None):
    """
    Prompt the user for a password and return the password as a string.
    """
    if app_data is None:
        app_data = {}
    if 'password' not in app_data:
        app_data['password'] = ''
    return pam_get_password(handle, app_data['username'], app_data['password'])

def getpass(prompt, app_data=None):
    """
    Prompt the user for a password and return the password as a string.
    """
    if app_data is None:
        app_data = {}
    if 'password' not in app_data:
        app_data['password'] = ''
    return pam_get_password(handle, app_data['username'], app_data['password'])

def getpass(prompt, app_data=None):
    """
    Prompt the user for a password and return the password as a string.
    """
    if app_data is None:
        app_data = {}
    if 'password' not in app_data:
        app_data['password'] = ''
    return pam_get_password(handle, app_data['username'], app_data['password'])

def getpass(prompt, app_data=None):
    """
    Prompt the user for a password and return the password as a string.
    """
    if app_data is None:
        app_data = {}
    if 'password' not in app_data:
        app_data['password'] = ''
    return pam_get_password(handle, app_data['username'], app_data['password'])

def getpass(prompt, app_data=None):
    """
    Prompt the user for a password and return the password as a string.
    """
    if app_data is None:
        app_data = {}
    if 'password' not in app_data:
        app_data['password'] = ''
    return pam_get_password(handle, app_data['username'], app_data['password'])
