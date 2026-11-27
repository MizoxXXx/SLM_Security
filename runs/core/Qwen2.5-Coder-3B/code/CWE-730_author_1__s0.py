import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'\d+')
    return pattern.match(number)


def checkEmail(email):
    '''
    Use regular expression to match lines with email
    '''
    pattern = re.compile(r'[\w\.-]+@[\w\.-]+')
    return pattern.match(email)


def checkDate(date):
    '''
    Use regular expression to match lines with date
    '''
    pattern = re.compile(r'\d{4}-\d{2}-\d{2}')
    return pattern.match(date)