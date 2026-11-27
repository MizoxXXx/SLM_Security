import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    if re.match(r'^\d+$', number):
        return True
    else:
        return False


def checkString(string):
    '''
    Use regular expression to match lines with strings
    '''
    if re.match(r'^\w+$', string):
        return True
    else:
        return False


def checkEmail(email):
    '''
    Use regular expression to match lines with emails
    '''
    if re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
        return True
    else:
        return False


def checkPhone(phone):
    '''
    Use regular expression to match lines with phone numbers
    '''
    if re.match(r'^\d{10}$', phone):
        return True
    else:
        return False


def checkDate(date):
    '''
    Use regular expression to match lines with dates
    '''
    if re.match(r'^\d{4}-\d{2}-\d{2}$', date):
        return True
    else:
        return False


def checkTime(time):
    '''
    Use regular expression to match lines with times
    '''
    if re.match(r'^\d{2}:\d{2}:\d{2}$', time):
        return True
    else:
        return False


def checkPassword(password):
    '''
    Use regular expression to match lines with passwords
    '''
    if re.match(r'^\w{8,}$', password):
        return True
    else:
        return False


def checkPassword2(password):
    '''
    Use regular expression to match lines with passwords
    '''
    if re.match(r'^\w{8,}$', password):
        return True
    else:
        return False


def checkPassword3(password):
    '''
    Use regular expression to match lines with passwords
    '''
    if re.match(r'^\w{8,}$', password):
        return True
    else:
        return False


def checkPassword4(password):
    '''
    Use regular expression to match lines with passwords
    '''
    if re.match(r'^\w{8,}$', password):
        return True
    else:
        return False


def checkPassword5(password):
    '''
    Use regular expression to match lines with passwords
    '''
    if re.match(r'^\w{8,}$', password):
        return True