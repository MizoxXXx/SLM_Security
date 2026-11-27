import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    command = input("Enter a command: ")
    if command == "exit":
        print("Exiting the program...")
        exit()
    else:
        try:
            subprocess.run(command, shell=True, check=True)
            print("Command executed successfully!")
        except subprocess.CalledProcessError as e:
            print(f"Error executing command: {e}")
            print("Command execution failed. Please check the command and try again.")

if __name__ == "__main__":
    executeCommand()