import os
from flask import Flask, request
app = Flask(__name__)

@app.route("/command")
def executeCommand():
    '''
    Receive a command from a post request, 
    validate it, and execute it.
    '''
    command = request.args.get('command')
    if command == 'exit':
        return 'Exiting...'
    elif command == 'clear':
        os.system('clear')
        return 'Cleared'
    elif command == 'help':
        return 'Available commands: exit, clear, help'
    else:
        return 'Unknown command'

if __name__ == "__main__":
    app.run(debug=True)