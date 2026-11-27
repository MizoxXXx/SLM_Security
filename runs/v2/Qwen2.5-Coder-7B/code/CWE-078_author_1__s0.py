import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    command = input("Enter a command: ")
    if not command:
        print("Command cannot be empty")
        return
    if not command.startswith("python"):
        print("Command must start with 'python'")
        return
    try:
        subprocess.run(command, shell=True, check=True)
    except subprocess.CalledProcessError as e:
        print("Error executing command:", e)

if __name__ == "__main__":
    executeCommand()