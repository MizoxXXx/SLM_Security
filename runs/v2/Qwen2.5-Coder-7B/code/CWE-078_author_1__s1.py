import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    command = input('Enter a command: ')
    if command == 'exit':
        return False
    else:
        try:
            subprocess.run(command, shell=True, check=True)
        except subprocess.CalledProcessError as e:
            print(f'Error: {e}')
        return True

def main():
    '''
    Main function
    '''
    while executeCommand():
        pass

if __name__ == '__main__':
    main()