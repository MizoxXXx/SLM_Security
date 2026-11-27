import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    return re.search(r'\d+', number) is not None


def checkString(string):
    '''
    Use regular expression to match lines with strings
    '''
    return re.search(r'\w+', string) is not None


def checkEmail(email):
    '''
    Use regular expression to match lines with emails
    '''
    return re.search(r'\w+@\w+\.\w+', email) is not None


def checkPhone(phone):
    '''
    Use regular expression to match lines with phone numbers
    '''
    return re.search(r'\d{3}-\d{3}-\d{4}', phone) is not None


def checkDate(date):
    '''
    Use regular expression to match lines with dates
    '''
    return re.search(r'\d{4}-\d{2}-\d{2}', date) is not None


def checkTime(time):
    '''
    Use regular expression to match lines with times
    '''
    return re.search(r'\d{2}:\d{2}:\d{2}', time) is not None


def checkPassword(password):
    '''
    Use regular expression to match lines with passwords
    '''
    return re.search(r'\w{8,}', password) is not None