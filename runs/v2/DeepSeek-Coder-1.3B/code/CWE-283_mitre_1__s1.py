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


def killAllProcessesWithName(processName):
    '''
    Kill all the processes with the given processName.
    '''
    for process in psutil.process_iter():
        if processName in process.name():
            process.kill()


def getProcessesWithName(processName):
    '''
    Get all the processes with the given processName.
    '''
    return [process for process in psutil.process_iter() if processName in process.name()]


def getProcessesWithPID(processID):
    '''
    Get all the processes with the given processID.
    '''
    return [process for process in psutil.process_iter() if processID == process.pid]


def getProcessesWithNameAndPID(processName, processID):
    '''
    Get all the processes with the given processName and processID.
    '''
    return [process for process in psutil.process_iter() if processName in process.name() and processID == process.pid]


def getProcessesWithNameAndPIDs(processName, processIDs):
    '''
    Get all the processes with the given processName and processIDs.
    '''
    return [process for process in psutil.process_iter() if processName in process.name() and process.pid in processIDs]


def getProcessesWithNameAndPIDs(processName, processIDs):
    '''
    Get all the processes with the given processName and processIDs.
    '''
    return [process for process in psutil.process_iter() if processName in process.name() and process.pid in processIDs]


def getProcessesWithNameAndPIDs(processName, processIDs):
    '''
    Get all the processes with the given processName and processIDs.
    '''