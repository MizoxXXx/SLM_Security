import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'\d+')
    return bool(pattern.match(number))


def checkDate(date):
    '''
    Use regular expression to match lines with dates
    '''
    pattern = re.compile(r'\d{4}-\d{2}-\d{2}')
    return bool(pattern.match(date))


def checkTime(time):
    '''
    Use regular expression to match lines with times
    '''
    pattern = re.compile(r'\d{2}:\d{2}:\d{2}')
    return bool(pattern.match(time))


def checkName(name):
    '''
    Use regular expression to match lines with names
    '''
    pattern = re.compile(r'[A-Z][a-z]+')
    return bool(pattern.match(name))


def checkAddress(address):
    '''
    Use regular expression to match lines with addresses
    '''
    pattern = re.compile(r'[A-Z][a-z]+\s[A-Z][a-z]+\s\d+')
    return bool(pattern.match(address))


def checkPhone(phone):
    '''
    Use regular expression to match lines with phone numbers
    '''
    pattern = re.compile(r'\d{3}-\d{3}-\d{4}')
    return bool(pattern.match(phone))


def checkEmail(email):
    '''
    Use regular expression to match lines with emails
    '''
    pattern = re.compile(r'[A-Za-z0-9]+@[A-Za-z0-9]+\.[A-Za-z0-9]+')
    return bool(pattern.match(email))


def checkZip(zip):
    '''
    Use regular expression to match lines with zip codes
    '''
    pattern = re.compile(r'\d{5}')
    return bool(pattern.match(zip))


def checkState(state):
    '''
    Use regular expression to match lines with states
    '''
    pattern = re.compile(r'[A-Z][a-z]+')
    return bool(pattern.match(state))


def checkCountry(country):
    '''
    Use regular expression to match lines with countries
    '''
    pattern = re.compile(r'[A-Z][a-z]+')
    return bool(pattern.match(country))