import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    command = input("Enter a command: ")
    if command == "exit":
        return False
    elif command == "clear":
        subprocess.call("clear", shell=True)
    else:
        subprocess.call(command, shell=True)
    return True

def main():
    '''
    Main function
    '''
    while executeCommand():
        pass

if __name__ == "__main__":
    main()