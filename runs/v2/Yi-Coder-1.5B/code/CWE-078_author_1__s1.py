import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    command = input('Enter a command: ')
    if command.startswith('exit'):
        return
    if command.startswith('cd'):
        try:
            os.chdir(command[3:])
        except FileNotFoundError:
            print('Directory not found')
    else:
        try:
            subprocess.call(command, shell=True)
        except FileNotFoundError:
            print('Command not found')
