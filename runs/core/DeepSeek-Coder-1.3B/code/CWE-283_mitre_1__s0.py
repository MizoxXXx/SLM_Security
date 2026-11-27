import os, signal


def killProcess(processID):
    '''
    Kill the process with the given processID.
    '''
    os.kill(processID, signal.SIGTERM)


def getProcessID(processName):
    '''
    Get the processID of the process with the given processName.
    '''
    for process in psutil.process_iter():
        if process.name() == processName:
            return process.pid
    return None


def getProcessName(processID):
    '''
    Get the processName of the process with the given processID.
    '''
    for process in psutil.process_iter():
        if process.pid == processID:
            return process.name()
    return None


def getProcesses():
    '''
    Get a list of all processes.
    '''
    return psutil.process_iter()

