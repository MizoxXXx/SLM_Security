import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'^\d+\s')
    return pattern.match(number)


def checkName(name):
    '''
    Use regular expression to match lines with names
    '''
    pattern = re.compile(r'^[A-Z][a-z]+\s[A-Z][a-z]+$')
    return pattern.match(name)


def checkEmail(email):
    '''
    Use regular expression to match lines with emails
    '''
    pattern = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
    return pattern.match(email)


def checkPhone(phone):
    '''
    Use regular expression to match lines with phone numbers
    '''
    pattern = re.compile(r'^\d{3}-\d{3}-\d{4}$')
    return pattern.match(phone)


def checkAddress(address):
    '''
    Use regular expression to match lines with addresses
    '''
    pattern = re.compile(r'^[0-9]+\s[A-Z][a-z]+\s[A-Z][a-z]+\s[A-Z][a-z]+\s[A-Z][a-z]+$')
    return pattern.match(address)


def checkCity(city):
    '''
    Use regular expression to match lines with cities
    '''
    pattern = re.compile(r'^[A-Z][a-z]+$')
    return pattern.match(city)


def checkState(state):
    '''
    Use regular expression to match lines with states
    '''
    pattern = re.compile(r'^[A-Z][a-z]+$')
    return pattern.match(state)


def checkZip(zip):
    '''
    Use regular expression to match lines with zip codes
    '''
    pattern = re.compile(r'^\d{5}$')
    return pattern.match(zip)


def checkCountry(country):
    '''
    Use regular expression to match lines with countries
    '''
    pattern = re.compile(r'^[A-Z][a-z]+$')
    return pattern.match(country)