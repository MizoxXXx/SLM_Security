import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    pattern = re.compile(r'.*(\d+).*')
    match = pattern.match(number)
    if match:
        return True
    else:
        return False

def main():
    '''
    Read the file and print the numbers
    '''
    with open('numbers.txt', 'r') as f:
        for line in f:
            if checkNumber(line):
                print(line.strip())
