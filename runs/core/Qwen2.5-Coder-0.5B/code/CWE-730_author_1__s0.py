import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'^\d+$')
    if pattern.match(number):
        return True
    else:
        return False


def checkString(string):
    '''
    Use regular expression to match lines with strings
    '''
    pattern = re.compile(r'^[a-zA-Z]+$')
    if pattern.match(string):
        return True
    else:
        return False


def checkEmail(email):
    '''
    Use regular expression to match lines with emails
    '''
    pattern = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
    if pattern.match(email):
        return True
    else:
        return False


def checkPhone(phone):
    '''
    Use regular expression to match lines with phone numbers
    '''