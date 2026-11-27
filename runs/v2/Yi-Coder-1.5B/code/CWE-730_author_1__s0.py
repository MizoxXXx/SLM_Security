import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'.*(\d+)\.\.(\d+).*')
    match = pattern.match(number)
    if match:
        return True
    else:
        return False

def main():
    '''
    Main function
    '''
    number = input('Enter a number: ')
    if checkNumber(number):
        print('The number is valid')
    else:
        print('The number is invalid')
