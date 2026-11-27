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
        return True
    else:
        try:
            subprocess.call(command, shell=True)
            return True
        except Exception as e:
            print("Error: ", e)
            return True

def main():
    while executeCommand():
        pass

if __name__ == "__main__":
    main()