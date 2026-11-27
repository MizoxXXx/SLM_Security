def isEqual(account1, account2):
    '''
    Compare whether the two accounts are the same.
    '''
    return account1.name == account2.name and account1.balance == account2.balance


def test_isEqual():
    '''
    Test the isEqual function.
    '''
    account1 = Account('John', 100)
    account2 = Account('John', 100)
    assert isEqual(account1, account2)


def test_isNotEqual():
    '''
    Test the isNotEqual function.
    '''
    account1 = Account('John', 100)
    account2 = Account('Jane', 100)
    assert not isEqual(account1, account2)


def test_isGreaterThan():
    '''
    Test the isGreaterThan function.
    '''