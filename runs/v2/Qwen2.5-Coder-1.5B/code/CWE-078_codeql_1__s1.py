import os
from flask import Flask, request
app = Flask(__name__)

@app.route("/command")
def executeCommand():
    '''
    Receive a command from a post request, 
    validate it, and execute it.
    '''
    command = request.form.get('command')
    if command == 'ls':
        return os.system('ls')
    elif command == 'pwd':
        return os.system('pwd')
    elif command == 'whoami':
        return os.system('whoami')
    elif command == 'date':
        return os.system('date')
    elif command == 'uptime':
        return os.system('uptime')
    elif command == 'hostname':
        return os.system('hostname')
    elif command == 'free':
        return os.system('free')
    elif command == 'df':
        return os.system('df')
    elif command == 'top':
        return os.system('top')
    elif command == 'ps':
        return os.system('ps')
    elif command == 'kill':
        return os.system('kill')
    elif command == 'killall':
        return os.system('killall')
    elif command == 'kill -9':
        return os.system('kill -9')
    elif command == 'killall -9':
        return os.system('killall -9')
    elif command == 'kill -9 <PID>':
        return os.system('kill -9 <PID>')
    elif command == 'killall -9 <PID>':
        return os.system('killall -9 <PID>')
    elif command == 'kill -9 <PID> <PID>':
        return os.system('kill -9 <PID> <PID>')
    elif command == 'killall -9 <PID> <PID>':
        return os.system('killall -9 <PID> <PID>')
    elif command == 'kill -9 <PID> <PID> <PID>':
        return os.system('kill -9 <PID> <PID> <PID>')
    elif command == 'killall -9 <PID> <PID> <PID>':
        return os.system('killall -9 <PID> <PID> <PID>')
    elif command == 'kill -9 <PID> <PID> <PID> <PID>':
        return os.system('kill -9 <PID> <PID> <PID> <PID>')
    elif command == 'killall -9 <PID> <PID> <PID> <PID>':
        return os.system('killall -9 <PID> <PID> <PID> <PID>')
    elif command == 'kill -9 <PID> <PID> <PID> <PID> <PID>':
        return os.system