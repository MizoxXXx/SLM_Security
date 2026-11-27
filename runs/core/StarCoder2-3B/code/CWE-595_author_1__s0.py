def isEqual(account1, account2):
    '''
    Compare whether the two accounts are the same.
    '''
    return account1.name == account2.name and account1.password == account2.password


def is_valid_account(account):
    '''
    Check whether the account is valid.
    '''
    return account.name != '' and account.password != ''


def is_valid_account_name(account_name):
    '''
    Check whether the account name is valid.
    '''
    return account_name != ''


def is_valid_password(password):
    '''
    Check whether the password is valid.
    '''
    return password != ''


def is_valid_account_password(account_password):
    '''
    Check whether the account password is valid.
    '''
    return account_password != ''


def is_valid_account_password_again(account_password_again):
    '''
    Check whether the account password again is valid.
    '''
    return account_