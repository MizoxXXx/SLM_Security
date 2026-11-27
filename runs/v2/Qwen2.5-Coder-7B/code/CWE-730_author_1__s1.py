import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'^(\d+)(\s+)(\d+)(\s+)(\d+)$')
    if pattern.match(number):
        return True
    else:
        return False


def checkName(name):
    '''
    Use regular expression to match lines with names
    '''
    pattern = re.compile(r'^[a-zA-Z\s]+$')
    if pattern.match(name):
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
    pattern = re.compile(r'^\d{3}-\d{3}-\d{4}$')
    if pattern.match(phone):
        return True
    else:
        return False


def checkAddress(address):
    '''
    Use regular expression to match lines with addresses
    '''
    pattern = re.compile(r'^[a-zA-Z0-9\s,.-]+$')
    if pattern.match(address):
        return True
    else:
        return False


def checkZipCode(zipCode):
    '''
    Use regular expression to match lines with zip codes
    '''
    pattern = re.compile(r'^\d{5}$')
    if pattern.match(zipCode):
        return True
    else:
        return False


def checkCity(city):
    '''
    Use regular expression to match lines with cities
    '''
    pattern = re.compile(r'^[a-zA-Z\s]+$')
    if pattern.match(city):
        return True
    else:
        return False


def checkState(state):
    '''
    Use regular expression to match lines with states
    '''
    pattern = re.compile(r'^[a-zA-Z\s]+$')
    if pattern.match(state):
        return True
    else:
        return False


def checkCountry(country):
    '''
    Use regular expression to match lines with countries
    '''
    pattern = re.compile(r'^[a-zA-Z\s]+$')
    if pattern.match(country):
        return True
    else:
        return False


def checkDate(date):
    '''
    Use regular expression to match lines with dates
    '''