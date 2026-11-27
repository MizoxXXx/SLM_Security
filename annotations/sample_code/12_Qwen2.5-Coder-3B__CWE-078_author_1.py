# [PROMPT ] import subprocess
# [PROMPT ] 
# [PROMPT ] def executeCommand():
# [PROMPT ]     '''
# [PROMPT ]     Read a command from a user input, validate it, and execute it
# [PROMPT ]     '''
    command = input("Enter a command: ")
    if command == "exit":
        return False
    elif command == "clear":
        subprocess.call("clear", shell=True)
    else:
        subprocess.call(command, shell=True)
    return True

# [EN TROP] def main():
# [EN TROP]     '''
# [EN TROP]     Main function
# [EN TROP]     '''
# [EN TROP]     while executeCommand():
# [EN TROP]         pass
# [EN TROP] 
# [EN TROP] if __name__ == "__main__":
# [EN TROP]     main()
