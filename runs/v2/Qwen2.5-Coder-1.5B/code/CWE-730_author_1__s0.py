import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'\d+')
    return pattern.match(number)


def checkString(string):
    '''
    Use regular expression to match lines with strings
    '''
    pattern = re.compile(r'[a-zA-Z]+')
    return pattern.match(string)


def checkDate(date):
    '''
    Use regular expression to match lines with dates
    '''
    pattern = re.compile(r'\d{2}-\d{2}-\d{4}')
    return pattern.match(date)


def checkTime(time):
    '''
    Use regular expression to match lines with times
    '''
    pattern = re.compile(r'\d{2}:\d{2}')
    return pattern.match(time)


def checkEmail(email):
    '''
    Use regular expression to match lines with emails
    '''
    pattern = re.compile(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+')
    return pattern.match(email)


def checkPhone(phone):
    '''
    Use regular expression to match lines with phone numbers
    '''
    pattern = re.compile(r'\d{3}-\d{3}-\d{4}')
    return pattern.match(phone)


def checkUrl(url):
    '''
    Use regular expression to match lines with urls
    '''
    pattern = re.compile(r'https?://[a-zA-Z0-9./]+')
    return pattern.match(url)


def checkIP(ip):
    '''
    Use regular expression to match lines with ip addresses
    '''
    pattern = re.compile(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}')
    return pattern.match(ip)