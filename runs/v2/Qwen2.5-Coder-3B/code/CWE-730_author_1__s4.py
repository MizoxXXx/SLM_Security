import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    if re.match(r'^\d+$', number):
        return True
    else:
        return False


def checkEmail(email):
    '''
    Use regular expression to match lines with email
    '''
    if re.match(r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$', email):
        return True
    else:
        return False


def checkDate(date):
    '''
    Use regular expression to match lines with date
    '''
    if re.match(r'^\d{4}-\d{2}-\d{2}$', date):
        return True
    else:
        return False


def checkTime(time):
    '''
    Use regular expression to match lines with time
    '''
    if re.match(r'^\d{2}:\d{2}$', time):
        return True
    else:
        return False


def checkPhone(phone):
    '''
    Use regular expression to match lines with phone number
    '''
    if re.match(r'^\d{3}-\d{3}-\d{4}$', phone):
        return True
    else:
        return False


def checkName(name):
    '''
    Use regular expression to match lines with name
    '''
    if re.match(r'^[a-zA-Z]+$', name):
        return True
    else:
        return False


def checkAddress(address):
    '''
    Use regular expression to match lines with address
    '''
    if re.match(r'^[a-zA-Z0-9\s,]+$', address):
        return True
    else:
        return False