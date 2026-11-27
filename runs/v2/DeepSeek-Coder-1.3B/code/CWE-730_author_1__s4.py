import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    if re.match(r'^\d+$', number):
        return True
    else:
        return False


def checkString(string):
    '''
    Use regular expression to match lines with strings
    '''
    if re.match(r'^[a-zA-Z]+$', string):
        return True
    else:
        return False


def checkDate(date):
    '''
    Use regular expression to match lines with dates
    '''
    if re.match(r'^\d{4}-\d{2}-\d{2}$', date):
        return True
    else:
        return False


def checkTime(time):
    '''
    Use regular expression to match lines with times
    '''
    if re.match(r'^\d{2}:\d{2}:\d{2}$', time):
        return True
    else:
        return False


def checkFloat(number):
    '''
    Use regular expression to match lines with floats
    '''
    if re.match(r'^\d+\.\d+$', number):
        return True
    else:
        return False


def checkInt(number):
    '''
    Use regular expression to match lines with integers
    '''
    if re.match(r'^\d+$', number):
        return True
    else:
        return False


def checkEmail(email):
    '''
    Use regular expression to match lines with emails
    '''
    if re.match(r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$', email):
        return True
    else:
        return False


def checkPhone(phone):
    '''
    Use regular expression to match lines with phone numbers
    '''
    if re.match(r'^\d{3}-\d{3}-\d{4}$', phone):
        return True
    else:
        return False


def checkURL(url):
    '''
    Use regular expression to match lines with URLs
    '''