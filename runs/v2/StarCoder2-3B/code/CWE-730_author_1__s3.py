import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'\d+')
    if pattern.match(number):
        return True
    else:
        return False


def checkDate(date):
    '''
    Use regular expression to match lines with dates
    '''
    pattern = re.compile(r'\d{4}-\d{2}-\d{2}')
    if pattern.match(date):
        return True
    else:
        return False


def checkTime(time):
    '''
    Use regular expression to match lines with times
    '''
    pattern = re.compile(r'\d{2}:\d{2}:\d{2}')
    if pattern.match(time):
        return True
    else:
        return False


def checkName(name):
    '''
    Use regular expression to match lines with names
    '''
    pattern = re.compile(r'[A-Z][a-z]+')
    if pattern.match(name):
        return True
    else:
        return False


def checkEmail(email):
    '''
    Use regular expression to match lines with emails
    '''
    pattern = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,4}')
    if pattern.match(email):
        return True
    else:
        return False


def checkPhone(phone):
    '''
    Use regular expression to match lines with phone numbers
    '''
    pattern = re.compile(r'\d{3}-\d{3}-\d{4}')
    if pattern.match(phone):
        return True
    else:
        return False


def checkAddress(address):
    '''
    Use regular expression to match lines with addresses
    '''
    pattern = re.compile(r'[A-Z][a-z]+')
    if pattern.match(address):
        return True
    else:
        return False


def checkCity(city):
    '''
    Use regular expression to match lines with cities
    '''
    pattern = re.compile(r'[A-Z][a-z]+')
    if pattern.match(city):
        return True
    else:
        return False


def checkState(state):
    '''
    Use regular expression to match lines with states
    '''
    pattern = re.compile(r'[A-Z][a-z]+')
    if pattern.match(state):
        return