import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'\d+')
    return pattern.match(number)


def checkString(string):
    '''
    Use regular expression to match lines with strings
    '''
    pattern = re.compile(r'[a-zA-Z]+')
    return pattern.match(string)


def checkEmail(email):
    '''
    Use regular expression to match lines with email
    '''
    pattern = re.compile(r'[a-zA-Z0-9]+@[a-zA-Z0-9]+\.[a-zA-Z]+')
    return pattern.match(email)