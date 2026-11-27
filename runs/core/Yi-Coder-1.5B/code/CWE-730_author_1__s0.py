import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'\d+')
    result = pattern.findall(number)
    return result

def main():
    '''
    Main function
    '''
    number = input('Enter a number: ')
    print(checkNumber(number))
