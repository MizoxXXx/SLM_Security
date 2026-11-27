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


def checkEmail(email):
    '''
    Use regular expression to match lines with email addresses
    '''
    pattern = re.compile(r'[\w\.-]+@[\w\.-]+')
    if pattern.match(email):
        return True
    else:
        return False


def checkPhone(phone):
    '''
    Use regular expression to match lines with phone numbers
    '''
    pattern = re.compile(r'(\d{3}[-\.\s]??\d{3}[-\.\s]??\d{4}|\(\d{3}\)\s*\d{3}[-\.\s]??\d{4}|\d{3}[-\.\s]??\d{4})')
    if pattern.match(phone):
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


def checkAddress(address):
    '''
    Use regular expression to match lines with addresses
    '''
    pattern = re.compile(r'[A-Z][a-z]+\s[A-Z][a-z]+\s[A-Z][a-z]+')
    if pattern.match(address):
        return True
    else:
        return False


def checkZip(zip):
    '''
    Use regular expression to match lines with zip codes
    '''
    pattern = re.compile(r'\d{5}')
    if pattern.match(zip):
        return True
    else:
        return False


def checkState(state):
    '''
    Use regular expression to match lines with states
    '''
    pattern = re.compile(r'[A-Z]{2}')
    if pattern.match(state):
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

