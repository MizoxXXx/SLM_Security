import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    while True:
        command = input('Enter a command: ')
        if command == 'exit':
            break