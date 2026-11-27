import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    # Read a command from a user input
    command = input('Enter a command: ')
    # Validate the command
    if command == 'exit':
        print('Exiting...')
        sys.exit()