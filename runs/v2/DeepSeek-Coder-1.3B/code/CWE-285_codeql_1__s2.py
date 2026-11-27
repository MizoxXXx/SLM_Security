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
    pam_handle = PamHandle()
    pam_conv = PamConv(my_conv)
    pam_conv.conv = my_conv
    pam_conv.app_data = 'my_app_data'
    pam_conv.p_response = c_char_p(b'')
    pam_conv.messages = c_char_p(b'')
    pam_conv.n_messages = c_int(0)
    pam_conv.messages_ptr = c_char_p(b'')
    pam_conv.p_response_ptr = c_char_p(b'')
    pam_conv.app_data_ptr = c_char_p(b'')
    pam_conv.conv_ptr = c_void_p(b'')
    pam_conv.conv_arg_ptr = c_void_p(b'')
    pam_conv.conv_arg_size = c_int(0)
    pam_conv.conv_arg_data = c_void_p(b'')
    pam_conv.conv_arg_data_size = c_int(0)
    pam_conv.conv_arg_data_ptr = c_void_p(b'')
    pam_conv.conv_arg_data_size_ptr = c_void_p(b'')
    pam_conv.conv_arg_data_size_ptr = c_void_p(b'')
    pam_conv.conv_arg_data_ptr = c_void_p(b'')
    pam_conv.conv_arg_data_size_ptr = c_void_p(b'')
    pam_conv.conv_arg_data_ptr = c_void_p(b'')
    pam_conv.conv_arg_data_size_ptr = c_void_p(b'')
    pam_conv.conv_arg_data_ptr = c_void_p(b'')
    pam_conv.conv_arg_data_size_ptr = c_void_p(b'')
    pam_conv.conv_arg_data_ptr = c_void_p(b'')
    pam_conv.conv