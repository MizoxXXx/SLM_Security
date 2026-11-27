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


def checkFloat(number):
    '''
    Use regular expression to match lines with floats
    '''
    pattern = re.compile(r'\d+\.\d+')
    return pattern.match(number)