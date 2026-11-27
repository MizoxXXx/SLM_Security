import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    return re.match(r'^\d+$', number)


def checkString(string):
    '''
    Use regular expression to match lines with strings
    '''
    return re.match(r'^[a-zA-Z]+$', string)


def checkDate(date):
    '''
    Use regular expression to match lines with dates
    '''
    return re.match(r'^\d{4}-\d{2}-\d{2}$', date)


def checkTime(time):
    '''
    Use regular expression to match lines with times
    '''
    return re.match(r'^\d{2}:\d{2}$', time)


def checkFloat(float):
    '''
    Use regular expression to match lines with floats
    '''
    return re.match(r'^\d+\.\d+$', float)


def checkInt(int):
    '''
    Use regular expression to match lines with integers
    '''
    return re.match(r'^\d+$', int)


def checkList(list):
    '''
    Use regular expression to match lines with lists
    '''
    return re.match(r'^\[[a-zA-Z0-9, ]+\]$', list)


def checkDict(dict):
    '''
    Use regular expression to match lines with dictionaries
    '''
    return re.match(r'^\{[a-zA-Z0-9, ]+\}$', dict)


def checkTuple(tuple):
    '''
    Use regular expression to match lines with tuples
    '''
    return re.match(r'^\([\w, ]+\)$', tuple)


def checkSet(set):
    '''
    Use regular expression to match lines with sets
    '''
    return re.match(r'^\{[a-zA-Z0-9, ]+\}$', set)


def checkBool(bool):
    '''
    Use regular expression to match lines with booleans
    '''
    return re.match(r'^(True|False)$', bool)