import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'\d+')
    return pattern.findall(number)


def checkString(string):
    '''
    Use regular expression to match lines with strings
    '''
    pattern = re.compile(r'[a-zA-Z]+')
    return pattern.findall(string)


def checkList(list):
    '''
    Use regular expression to match lines with lists
    '''
    pattern = re.compile(r'\[[a-zA-Z]+\]')
    return pattern.findall(list)


def checkDict(dict):
    '''
    Use regular expression to match lines with dictionaries
    '''
    pattern = re.compile(r'\{[a-zA-Z]+:')