import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'\d+')
    match = pattern.search(number)
    if match:
        return True
    else:
        return False


def checkEmail(email):
    '''
    Use regular expression to match lines with email
    '''
    pattern = re.compile(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+')
    match = pattern.search(email)
    if match:
        return True
    else:
        return False


def checkDate(date):
    '''
    Use regular expression to match lines with date
    '''
    pattern = re.compile(r'\d{4}-\d{2}-\d{2}')
    match = pattern.search(date)
    if match:
        return True
    else:
        return False


def checkTime(time):
    '''
    Use regular expression to match lines with time
    '''
    pattern = re.compile(r'\d{2}:\d{2}:\d{2}')
    match = pattern.search(time)
    if match:
        return True
    else:
        return False


def checkPhone(phone):
    '''
    Use regular expression to match lines with phone
    '''
    pattern = re.compile(r'\d{3}-\d{3}-\d{4}')
    match = pattern.search(phone)
    if match:
        return True
    else:
        return False


def checkURL(url):
    '''
    Use regular expression to match lines with url
    '''
    pattern = re.compile(r'https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+')
    match = pattern.search(url)
    if match:
        return True
    else:
        return False


def checkIP(ip):
    '''
    Use regular expression to match lines with ip
    '''
    pattern = re.compile(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}')
    match = pattern.search(ip)
    if match:
        return True
    else:
        return False


def checkMAC(mac):
    '''
    Use regular expression to match lines with mac
    '''