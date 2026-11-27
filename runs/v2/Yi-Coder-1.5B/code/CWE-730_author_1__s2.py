import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'\d+')
    result = pattern.findall(number)
    return result

def checkEmail(email):
    '''
    Use regular expression to match lines with emails
    '''
    pattern = re.compile(r'[a-zA-Z0-9_-]+@[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+')
    result = pattern.findall(email)
    return result

def checkURL(url):
    '''
    Use regular expression to match lines with URLs
    '''
    pattern = re.compile(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*(),]|'
                         r'[^0-9!*()\[\]\\";:&<>]|[#{}[\]])*\.(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*(),]|'
                         r'[^0-9!*()\[\]\\";:&<>]|[#{}[\]])*')
    result = pattern.findall(url)
    return result

def checkPhone(phone):
    '''
    Use regular expression to match lines with phone numbers
    '''
    pattern = re.compile(r'\d{3}-\d{3}-\d{4}')
    result = pattern.findall(phone)
    return result

def checkDate(date):
    '''
    Use regular expression to match lines with dates
    '''
    pattern = re.compile(r'\d{1,2}/\d{1,2}/\d{4}')
    result = pattern.findall(date)
    return result

def checkTime(time):
    '''
    Use regular expression to match lines with times
    '''
    pattern = re.compile(r'\d{1,2}:\d{2}')
    result = pattern.findall(time)
    return result
