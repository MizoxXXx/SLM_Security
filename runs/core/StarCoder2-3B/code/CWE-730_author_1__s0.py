import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'^\d+$')
    return pattern.match(number)


def checkEmail(email):
    '''
    Use regular expression to match lines with email
    '''
    pattern = re.compile(r'^\w+@\w+\.\w+$')
    return pattern.match(email)


def checkPhone(phone):
    '''
    Use regular expression to match lines with phone
    '''
    pattern = re.compile(r'^\d{3}-\d{3}-\d{4}$')
    return pattern.match(phone)


def checkName(name):
    '''
    Use regular expression to match lines with name
    '''
    pattern = re.compile(r'^[A-Z][a-z]+$')
    return pattern.match(name)

