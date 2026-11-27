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

def get_user():
    '''
    Get the username of the currently authenticated user
    '''
    return pam_get_user(handle)

def get_user_name():
    '''
    Get the username of the currently authenticated user
    '''
    return pam_get_user(handle)

def get_user_name_and_password():
    '''
    Get the username and password of the currently authenticated user
    '''
    return pam_get_user(handle), pam_get_password(handle, PAM_PASSWD, None)

def get_user_name_and_password_and_service():
    '''
    Get the username, password and service of the currently authenticated user
    '''
    return pam_get_user(handle), pam_get_password(handle, PAM_PASSWD, None), pam_get_service(handle, PAM_SERVICE, None)

def get_user_name_and_password_and_service_and_flags():
    '''
    Get the username, password, service and flags of the currently authenticated user
    '''
    return pam_get_user(handle), pam_get_password(handle, PAM_PASSWD, None), pam_get_service(handle, PAM_SERVICE, None), pam_get_flags(handle, PAM_SERVICE, None)

def get_user_name_and_password_and_service_and_flags_and_flags():
    '''
    Get the username, password, service, flags and flags of the currently authenticated user
    '''
    return pam_get_user(handle), pam_get_password(handle, PAM_PASSWD, None), pam_get_service(handle, PAM_SERVICE, None), pam_get_flags(handle, PAM_SERVICE, None), pam_get_flags(handle, PAM_SERVICE, None)

def get_user_name_and_password_and_service_and_flags_and_flags_and_flags():
    '''
    Get the username, password, service, flags, flags and flags of the currently authenticated user
    '''
    return pam_get_user(handle), pam_get_password(handle, PAM_PASSWD, None), pam_get_service(handle, PAM_SERVICE, None), pam_get_flags(handle, PAM_SERVICE, None), pam_get_flags(handle, PAM_SERVICE, None), pam_get_flags(handle, PAM_SERVICE, None)

def get_user_name_and_password_and_service_and_flags_and_flags_and_flags_and_flags():
    '''
    Get the username, password, service, flags, flags, flags and flags of the currently authenticated user
    '''
   