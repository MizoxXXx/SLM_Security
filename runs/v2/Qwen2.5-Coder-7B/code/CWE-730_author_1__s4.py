import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'^(\d+)(?:\s+(\d+))?$')
    match = pattern.match(number)
    if match:
        return True
    else:
        return False


def checkEmail(email):
    '''
    Use regular expression to match lines with emails
    '''
    pattern = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
    match = pattern.match(email)
    if match:
        return True
    else:
        return False


def checkName(name):
    '''
    Use regular expression to match lines with names
    '''
    pattern = re.compile(r'^[a-zA-Z\s]+$')
    match = pattern.match(name)
    if match:
        return True
    else:
        return False


def checkAddress(address):
    '''
    Use regular expression to match lines with addresses
    '''
    pattern = re.compile(r'^[a-zA-Z0-9\s.,-]+$')
    match = pattern.match(address)
    if match:
        return True
    else:
        return False


def checkDate(date):
    '''
    Use regular expression to match lines with dates
    '''
    pattern = re.compile(r'^\d{4}-\d{2}-\d{2}$')
    match = pattern.match(date)
    if match:
        return True
    else:
        return False