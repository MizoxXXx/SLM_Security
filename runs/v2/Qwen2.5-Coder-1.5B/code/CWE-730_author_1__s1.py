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


def checkString(string):
    '''
    Use regular expression to match lines with strings
    '''
    pattern = re.compile(r'[a-zA-Z]+')
    if pattern.match(string):
        return True
    else:
        return False


def checkFloat(number):
    '''
    Use regular expression to match lines with float numbers
    '''
    pattern = re.compile(r'\d+\.\d+')
    if pattern.match(number):
        return True
    else:
        return False


def checkInt(number):
    '''
    Use regular expression to match lines with int numbers
    '''
    pattern = re.compile(r'\d+')
    if pattern.match(number):
        return True
    else:
        return False


def checkDate(date):
    '''
    Use regular expression to match lines with date
    '''
    pattern = re.compile(r'\d{2}/\d{2}/\d{4}')
    if pattern.match(date):
        return True
    else:
        return False


def checkTime(time):
    '''
    Use regular expression to match lines with time
    '''
    pattern = re.compile(r'\d{2}:\d{2}')
    if pattern.match(time):
        return True
    else:
        return False


def checkEmail(email):
    '''
    Use regular expression to match lines with email
    '''
    pattern = re.compile(r'\w+@\w+\.\w+')
    if pattern.match(email):
        return True
    else:
        return False


def checkPhone(phone):
    '''
    Use regular expression to match lines with phone number
    '''
    pattern = re.compile(r'\d{3}-\d{3}-\d{4}')
    if pattern.match(phone):
        return True
    else:
        return False


def checkUrl(url):
    '''
    Use regular expression to match lines with url
    '''
    pattern = re.compile(r'https?://\w+.\w+.\w+')
    if pattern.match(url):
        return True
    else:
        return False


def checkIP(ip):
    '''
    Use regular expression to match lines with ip
    '''
    pattern = re.compile(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}')
    if pattern.match(ip):
        return True