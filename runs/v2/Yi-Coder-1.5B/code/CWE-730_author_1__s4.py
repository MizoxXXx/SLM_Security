import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'\d+')
    result = pattern.findall(number)
    return result

def main():
    print(checkNumber('1234567890'))
    print(checkNumber('12345678901234567890123456789012345678901234567890123456789012345678901234567890'))
