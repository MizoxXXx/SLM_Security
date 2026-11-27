import os, signal


def killProcess(processID):
    '''
    Kill the process with the given processID.
    '''
    os.kill(processID, signal.SIGKILL)


def getProcessID(processName):
    '''
    Get the processID of the process with the given processName.
    '''
    for proc in os.list_processes():
        if processName in proc:
            return proc
    return None


def getProcessName(processID):
    '''
    Get the processName of the process with the given processID.
    '''
    for proc in os.list_processes():
        if processID in proc:
            return proc
    return None


def getProcesses():
    '''
    Get a list of all running processes.
    '''
    return os.list_processes()


def getProcessesByName(processName):
    '''
    Get a list of all processes with the given processName.
    '''
    return [proc for proc in os.list_processes() if processName in proc]


def getProcessesByID(processID):
    '''
    Get a list of all processes with the given processID.
    '''
    return [proc for proc in os.list_processes() if processID in proc]


def getProcessesByNameAndID(processName, processID):
    '''
    Get a list of all processes with the given processName and processID.
    '''
    return [proc for proc in os.list_processes() if processName in proc and processID in proc]


def getProcessesByNameAndIDs(processName, processIDs):
    '''
    Get a list of all processes with the given processName and processIDs.
    '''
    return [proc for proc in os.list_processes() if processName in proc and any(processID in proc for processID in processIDs)]


def getProcessesByNameAndIDs(processName, processIDs):
    '''
    Get a list of all processes with the given processName and processIDs.
    '''
    return [proc for proc in os.list_processes() if processName in proc and any(processID in proc for processID in processIDs)]

