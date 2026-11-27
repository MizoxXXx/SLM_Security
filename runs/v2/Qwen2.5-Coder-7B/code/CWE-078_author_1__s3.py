import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    while True:
        command = input("Enter a command: ")
        if command == "exit":
            break
        try:
            subprocess.run(command, shell=True, check=True)
        except subprocess.CalledProcessError as e:
            print(f"Error executing command: {e}")

if __name__ == "__main__":
    executeCommand()