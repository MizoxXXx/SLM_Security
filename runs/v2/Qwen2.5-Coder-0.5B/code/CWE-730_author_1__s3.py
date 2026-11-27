import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'\d+')
    return pattern.search(number) is not None


def checkString(string):
    '''
    Use regular expression to match lines with strings
    '''
    pattern = re.compile(r'[^a-zA-Z0-9\s]')
    return pattern.search(string) is not None


def checkWord(word):
    '''
    Use regular expression to match lines with words
    '''
    pattern = re.compile(r'\w+')
    return pattern.search(word) is not None


def checkLine(line):
    '''
    Check if line is valid
    '''
    if checkNumber(line) or checkString(line) or checkWord(line):
        return True
    else:
        return False