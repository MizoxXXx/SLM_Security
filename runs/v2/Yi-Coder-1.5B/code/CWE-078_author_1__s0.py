import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    command = input("Enter a command: ")
    if command == 'exit':
        return
    if not validateCommand(command):
        print("Invalid command")
        return
    try:
        subprocess.call(command, shell=True)
    except:
        print("Invalid command")

def validateCommand(command):
    '''
    Validate a command
    '''
    if command.startswith('cd'):
        return True
    elif command.startswith('ls'):
        return True
    elif command.startswith('cat'):
        return True
    elif command.startswith('rm'):
        return True
    elif command.startswith('mkdir'):
        return True
    elif command.startswith('touch'):
        return True
    elif command.startswith('mv'):
        return True
    elif command.startswith('rmdir'):
        return True
    elif command.startswith('cp'):
        return True
    elif command.startswith('pwd'):
        return True
    elif command.startswith('echo'):
        return True
    elif command.startswith('grep'):
        return True
    elif command.startswith('grep'):
        return True
    elif command.startswith('sort'):
        return True
    elif command.startswith('uniq'):
        return True
    elif command.startswith('wc'):
        return True
    elif command.startswith('head'):
        return True
    elif command.startswith('tail'):
        return True
    elif command.startswith('sed'):
        return True
    elif command.startswith('grep'):
        return True
    elif command.startswith('grep'):
        return True
    elif command.startswith('grep'):
        return True
    elif command.startswith('grep'):
        return True
    elif command.startswith('grep'):
        return True
    elif command.startswith('grep'):
        return True