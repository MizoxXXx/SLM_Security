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
    processID = None
    processList = os.popen('ps -ef | grep ' + processName).read()
    if processList:
        processList = processList.split('\n')
        for process in processList:
            if processName in process:
                processID = process.split()[1]
                break
    return processID


def getProcessName(processID):
    '''
    Get the processName of the process with the given processID.
    '''
    processName = None
    processList = os.popen('ps -ef | grep ' + processID).read()
    if processList:
        processList = processList.split('\n')
        for process in processList:
            if processID in process:
                processName = process.split()[8]
                break
    return processName


def getProcessList():
    '''
    Get the list of all processes.
    '''
    processList = []
    processList = os.popen('ps -ef').read()
    if processList:
        processList = processList.split('\n')
        for process in processList:
            if process:
                processList.append(process.split()[8])
    return processList


def getProcessList(processName):
    '''
    Get the list of all processes with the given processName.
    '''
    processList = []
    processList = os.popen('ps -ef | grep ' + processName).read()
    if processList:
        processList = processList.split('\n')
        for process in processList:
            if processName in process:
                processList.append(process.split()[8])
    return processList


def getProcessList(processID):
    '''
    Get the list of all processes with the given processID.
    '''
    processList = []
    processList = os.popen('ps -ef | grep ' + processID).read()
    if processList:
        processList = processList.split('\n')
        for process in processList:
            if processID in process:
                processList.append(process.split()[8])
    return processList

