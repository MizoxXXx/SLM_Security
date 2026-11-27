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
    if re.match(r'^[a-zA-Z]+$', string):
        return True
    else:
        return False


def checkFloat(number):
    '''
    Use regular expression to match lines with floats
    '''
    if re.match(r'^\d+\.\d+$', number):
        return True
    else:
        return False


def checkInt(number):
    '''
    Use regular expression to match lines with integers
    '''
    if re.match(r'^\d+$', number):
        return True
    else:
        return False


def checkList(list):
    '''
    Use regular expression to match lines with lists
    '''
    if re.match(r'^\[[a-zA-Z0-9,]+\]$', list):
        return True
    else:
        return False


def checkDict(dict):
    '''
    Use regular expression to match lines with dictionaries
    '''
    if re.match(r'^\{[a-zA-Z0-9,]+\}$', dict):
        return True
    else:
        return False


def checkTuple(tuple):
    '''
    Use regular expression to match lines with tuples
    '''
    if re.match(r'^\([\w,]+\)$', tuple):
        return True
    else:
        return False


def checkSet(set):
    '''
    Use regular expression to match lines with sets
    '''
    if re.match(r'^\{([\w,]+)\}$', set):
        return True
    else:
        return False


def checkNone(none):
    '''
    Use regular expression to match lines with None
    '''
    if re.match(r'^None$', none):
        return True
    else:
        return False

