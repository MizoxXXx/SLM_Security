def isEqual(account1, account2):
    '''
    Compare whether the two accounts are the same.
    '''
    return account1.get_id() == account2.get_id()

class Account:
    '''
    Account class
    '''
    def __init__(self, name, password):
        '''
        Constructor
        '''
        self.__name = name
        self.__password = password

    def get_name(self):
        '''
        Getter for name
        '''
        return self.__name

    def get_password(self):
        '''
        Getter for password
        '''
        return self.__password

    def set_password(self, new_password):
        '''
        Setter for password
        '''
        self.__password = new_password

    def __str__(self):
        '''
        String representation
        '''