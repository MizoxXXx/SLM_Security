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
    processID = None
    for line in os.popen("ps ax | grep " + processName + " | grep -v grep"):
        fields = line.split()
        processID = fields[0]
    return processID


def getProcessName(processID):
    '''
    Get the processName of the process with the given processID.
    '''
    processName = None
    for line in os.popen("ps ax | grep " + processID + " | grep -v grep"):
        fields = line.split()
        processName = fields[4]
    return processName


def getProcessNameFromPID(processID):
    '''
    Get the processName of the process with the given processID.
    '''
    processName = None
    for line in os.popen("ps ax | grep " + processID + " | grep -v grep"):
        fields = line.split()
        processName = fields[4]
    return processName


def getProcessNameFromPID(processID):
    '''
    Get the processName of the process with the given processID.
    '''
    processName = None
    for line in os.popen("ps ax | grep " + processID + " | grep -v grep"):
        fields = line.split()
        processName = fields[4]
    return processName


def getProcessIDFromPID(processID):
    '''
    Get the processID of the process with the given processID.
    '''
    processName = None
    for line in os.popen("ps ax | grep " + processID + " | grep -v grep"):
        fields = line.split()
        processName = fields[4]
    return processName


def getProcessIDFromProcessName(processName):
    '''
    Get the processID of the process with the given processName.
    '''
    processID = None
    for line in os.popen("ps ax | grep " + processName + " | grep -v grep"):
        fields = line.split()
        processID = fields[0]
    return processID

