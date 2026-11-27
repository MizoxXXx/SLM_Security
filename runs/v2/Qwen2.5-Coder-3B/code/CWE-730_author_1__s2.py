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
    Use regular expression to match lines with email
    '''
    pattern = re.compile(r'\w+@\w+\.\w+')
    result = pattern.findall(email)
    return result


def checkPhone(phone):
    '''
    Use regular expression to match lines with phone number
    '''
    pattern = re.compile(r'\d{3}-\d{3}-\d{4}')
    result = pattern.findall(phone)
    return result


def checkDate(date):
    '''
    Use regular expression to match lines with date
    '''
    pattern = re.compile(r'\d{2}/\d{2}/\d{4}')
    result = pattern.findall(date)
    return result


def checkName(name):
    '''
    Use regular expression to match lines with name
    '''
    pattern = re.compile(r'[A-Z][a-z]+')
    result = pattern.findall(name)
    return result


def checkPassword(password):
    '''
    Use regular expression to match lines with password
    '''
    pattern = re.compile(r'[A-Z][a-z]{5,10}\d{2,4}')
    result = pattern.findall(password)
    return result


def checkURL(url):
    '''
    Use regular expression to match lines with URL
    '''
    pattern = re.compile(r'http://\w+\.\w+')
    result = pattern.findall(url)
    return result


def checkIP(ip):
    '''
    Use regular expression to match lines with IP
    '''
    pattern = re.compile(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}')
    result = pattern.findall(ip)
    return result


def checkTime(time):
    '''
    Use regular expression to match lines with time
    '''
    pattern = re.compile(r'\d{1,2}:\d{1,2}')
    result = pattern.findall(time)
    return result


def checkZip(zip):
    '''
    Use regular expression to match lines with zip code
    '''
    pattern = re.compile(r'\d{5}')
    result = pattern.findall(zip)
    return result


def checkSSN(ssn):
    '''
    Use regular expression to match lines with SSN
    '''