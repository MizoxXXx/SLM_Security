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
    processID = os.popen('ps -ef | grep ' + processName + ' | grep -v grep | awk \'{print $2}\'').read()
    return processID

def getProcessName(processID):
    '''
    Get the processName of the process with the given processID.
    '''
    processName = os.popen('ps -ef | grep ' + processID + ' | grep -v grep | awk \'{print $8}\'').read()
    return processName

def getProcessNameAndID(processID):
    '''
    Get the processName and processID of the process with the given processID.
    '''
    processName = os.popen('ps -ef | grep ' + processID + ' | grep -v grep | awk \'{print $8}\'').read()
    return processName, processID

def getProcessNameAndID(processID):
    '''
    Get the processName and processID of the process with the given processID.
    '''
    processName = os.popen('ps -ef | grep ' + processID + ' | grep -v grep | awk \'{print $8}\'').read()
    return processName, processID

def getProcessIDAndName(processName):
    '''
    Get the processID and processName of the process with the given processName.
    '''
    processID = os.popen('ps -ef | grep ' + processName + ' | grep -v grep | awk \'{print $2}\'').read()
    return processID, processName

def getProcessIDAndName(processName):
    '''
    Get the processID and processName of the process with the given processName.
    '''
    processID = os.popen('ps -ef | grep ' + processName + ' | grep -v grep | awk \'{print $2}\'').read()
    return processID, processName

def getProcessIDAndName(processName):
    '''
    Get the processID and processName of the process with the given processName.
    '''