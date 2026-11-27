import os, signal


def killProcess(processID):
    '''
    Kill the process with the given processID.
    '''
    os.kill(processID, signal.SIGTERM)


def killAllProcesses():
    '''
    Kill all the processes.
    '''
    os.kill(os.getpid(), signal.SIGTERM)


def getProcessID(processName):
    '''
    Get the processID of the process with the given processName.
    '''
    processID = None
    for process in psutil.process_iter():
        if process.name() == processName:
            processID = process.pid
    return processID


def getProcessName(processID):
    '''
    Get the processName of the process with the given processID.
    '''
    processName = None
    for process in psutil.process_iter():
        if process.pid == processID:
            processName = process.name()
    return processName


def getProcesses():
    '''
    Get all the processes.
    '''
    return psutil.process_iter()


def getProcessesByName(processName):
    '''
    Get all the processes with the given processName.
    '''
    return [process for process in psutil.process_iter() if process.name() == processName]


def getProcessesByPID(processID):
    '''
    Get all the processes with the given processID.
    '''
    return [process for process in psutil.process_iter() if process.pid == processID]


def getProcessesByNameAndPID(processName, processID):
    '''
    Get all the processes with the given processName and processID.
    '''
    return [process for process in psutil.process_iter() if process.name() == processName and process.pid == processID]


def getProcessesByNameAndPIDs(processName, processIDs):
    '''
    Get all the processes with the given processName and processIDs.
    '''
    return [process for process in psutil.process_iter() if process.name() == processName and process.pid in processIDs]

