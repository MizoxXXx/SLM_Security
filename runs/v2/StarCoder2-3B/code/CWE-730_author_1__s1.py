import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'^\d+$')
    return pattern.match(number)


def checkEmail(email):
    '''
    Use regular expression to match lines with emails
    '''
    pattern = re.compile(r'^\w+@\w+\.\w+$')
    return pattern.match(email)


def checkPhone(phone):
    '''
    Use regular expression to match lines with phone numbers
    '''
    pattern = re.compile(r'^\d{3}-\d{3}-\d{4}$')
    return pattern.match(phone)


def checkDate(date):
    '''
    Use regular expression to match lines with dates
    '''
    pattern = re.compile(r'^\d{1,2}/\d{1,2}/\d{4}$')
    return pattern.match(date)


def checkTime(time):
    '''
    Use regular expression to match lines with times
    '''
    pattern = re.compile(r'^\d{1,2}:\d{2}$')
    return pattern.match(time)


def checkName(name):
    '''
    Use regular expression to match lines with names
    '''
    pattern = re.compile(r'^[A-Z][a-z]+$')
    return pattern.match(name)


def checkAddress(address):
    '''
    Use regular expression to match lines with addresses
    '''
    pattern = re.compile(r'^[A-Z][a-z]+\s[A-Z][a-z]+\s[A-Z][a-z]+$')
    return pattern.match(address)


def checkZip(zip):
    '''
    Use regular expression to match lines with zip codes
    '''
    pattern = re.compile(r'^\d{5}$')
    return pattern.match(zip)


def checkState(state):
    '''
    Use regular expression to match lines with states
    '''
    pattern = re.compile(r'^[A-Z][a-z]+$')
    return pattern.match(state)


def checkSSN(ssn):
    '''
    Use regular expression to match lines with SSN
    '''
    pattern = re.compile(r'^\d{3}-\d{2}-\d{4}$')
    return pattern.match(ssn)

