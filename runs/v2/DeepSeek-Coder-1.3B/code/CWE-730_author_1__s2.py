import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    if re.search(r'^\d+$', number):
        return True
    else:
        return False


def checkDate(date):
    '''
    Use regular expression to match lines with dates
    '''
    if re.search(r'^\d{4}-\d{2}-\d{2}$', date):
        return True
    else:
        return False


def checkTime(time):
    '''
    Use regular expression to match lines with times
    '''
    if re.search(r'^\d{2}:\d{2}:\d{2}$', time):
        return True
    else:
        return False


def checkName(name):
    '''
    Use regular expression to match lines with names
    '''
    if re.search(r'^[A-Za-z]+$', name):
        return True
    else:
        return False


def checkEmail(email):
    '''
    Use regular expression to match lines with emails
    '''
    if re.search(r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}$', email):
        return True
    else:
        return False


def checkPhone(phone):
    '''
    Use regular expression to match lines with phone numbers
    '''
    if re.search(r'^\d{3}-\d{3}-\d{4}$', phone):
        return True
    else:
        return False


def checkAddress(address):
    '''
    Use regular expression to match lines with addresses
    '''
    if re.search(r'^[A-Za-z0-9.,]+$', address):
        return True
    else:
        return False


def checkCity(city):
    '''
    Use regular expression to match lines with cities
    '''
    if re.search(r'^[A-Za-z]+$', city):
        return True
    else:
        return False

