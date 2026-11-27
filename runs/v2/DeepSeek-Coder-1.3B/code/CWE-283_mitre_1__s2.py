import os, signal


def killProcess(processID):
    '''
    Kill the process with the given processID.
    '''
    os.kill(processID, signal.SIGTERM)


def killAllProcesses():
    '''
    Kill all processes.
    '''
    os.kill(os.getpid(), signal.SIGTERM)


def getProcessID(processName):
    '''
    Get the processID of the process with the given processName.
    '''
    return subprocess.check_output(['pgrep', processName]).decode('utf-8').strip()


def getProcessName(processID):
    '''
    Get the processName of the process with the given processID.
    '''
    return subprocess.check_output(['ps', '-p', processID, '-o', 'comm=']).decode('utf-8').strip()


def getProcesses():
    '''
    Get a list of all running processes.
    '''
    return subprocess.check_output(['ps', '-e']).decode('utf-8').split('\n')


def getProcessesByName(processName):
    '''
    Get a list of all processes with the given processName.
    '''
    return subprocess.check_output(['ps', '-e', '--format', 'pid,comm']).decode('utf-8').split('\n')


def getProcessesByNameAndPID(processName):
    '''
    Get a list of all processes with the given processName and PID.
    '''
    return subprocess.check_output(['ps', '-e', '--format', 'pid,comm']).decode('utf-8').split('\n')


def getProcessesByPID(processID):
    '''
    Get a list of all processes with the given processID.
    '''
    return subprocess.check_output(['ps', '-p', processID, '-o', 'comm=']).decode('utf-8').split('\n')


def getProcessesByPIDAndName(processID):
    '''
    Get a list of all processes with the given processID and name.
    '''