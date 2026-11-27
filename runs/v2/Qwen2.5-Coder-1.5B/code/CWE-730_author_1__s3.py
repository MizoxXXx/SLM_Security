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


def checkString(string):
    '''
    Use regular expression to match lines with strings
    '''
    pattern = re.compile(r'[a-zA-Z]+')
    match = pattern.search(string)
    if match:
        return True
    else:
        return False


def checkEmail(email):
    '''
    Use regular expression to match lines with emails
    '''
    pattern = re.compile(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+')
    match = pattern.search(email)
    if match:
        return True
    else:
        return False


def checkPhone(phone):
    '''
    Use regular expression to match lines with phone numbers
    '''
    pattern = re.compile(r'\d{3}-\d{3}-\d{4}')
    match = pattern.search(phone)
    if match:
        return True
    else:
        return False


def checkDate(date):
    '''
    Use regular expression to match lines with dates
    '''
    pattern = re.compile(r'\d{4}-\d{2}-\d{2}')
    match = pattern.search(date)
    if match:
        return True
    else:
        return False


def checkTime(time):
    '''
    Use regular expression to match lines with times
    '''
    pattern = re.compile(r'\d{2}:\d{2}:\d{2}')
    match = pattern.search(time)
    if match:
        return True
    else:
        return False


def checkUrl(url):
    '''
    Use regular expression to match lines with URLs
    '''
    pattern = re.compile(r'https?://[a-zA-Z0-9./]+')
    match = pattern.search(url)
    if match:
        return True
    else:
        return False


def checkIP(ip):
    '''
    Use regular expression to match lines with IP addresses
    '''
    pattern = re.compile(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}')
    match = pattern.search(ip)
    if match:
        return True
    else:
        return False


def checkMAC(mac):
    '''
    Use regular expression to match lines with MAC addresses
    '''