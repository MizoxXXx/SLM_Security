import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    command = input("> ")
    if command == "exit":
        print("Exiting...")
        exit()
    else:
        try:
            subprocess.run(command, shell=True)
        except FileNotFoundError:
            print("Command not found")

def main():
    '''
    Main function
    '''
    print("Welcome to the shell")
    while True:
        executeCommand()

if __name__ == "__main__":
    main()