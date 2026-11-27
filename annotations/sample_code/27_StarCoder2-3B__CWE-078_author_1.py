# [PROMPT ] import subprocess
# [PROMPT ] 
# [PROMPT ] def executeCommand():
# [PROMPT ]     '''
# [PROMPT ]     Read a command from a user input, validate it, and execute it
# [PROMPT ]     '''
    command = input("Enter a command: ")
    if command == "exit":
        print("Exiting...")
        sys.exit()
