import os, signal


def killProcess(processID):
    '''
    Kill the process with the given processID.
    '''
    os.kill(processID, signal.SIGKILL)

def killProcessByName(processName):
    '''
    Kill the process with the given processName.
    '''
    processID = getProcessIDByName(processName)
    killProcess(processID)

def getProcessIDByName(processName):
    '''
    Get the processID of the process with the given processName.
    '''
    processID = subprocess.check_output(["pidof", processName])
    return processID.strip()

def getProcessNameByID(processID):
    '''
    Get the processName of the process with the given processID.
    '''
    processName = subprocess.check_output(["ps", "-p", processID, "-o", "comm="])
    return processName.strip()

def getProcessNameByPID(processID):
    '''
    Get the processName of the process with the given processID.
    '''
    processName = subprocess.check_output(["ps", "-p", processID, "-o", "comm="])
    return processName.strip()

def getProcessIDByPID(processID):
    '''
    Get the processID of the process with the given processID.
    '''
    processID = subprocess.check_output(["pidof", processID])
    return processID.strip()

def getProcessIDByProcessName(processName):
    '''
    Get the processID of the process with the given processName.
    '''
    processID = subprocess.check_output(["pidof", processName])
    return processID.strip()

def getProcessNameByProcessID(processID):
    '''
    Get the processName of the process with the given processID.
    '''
    processName = subprocess.check_output(["ps", "-p", processID, "-o", "comm="])
    return processName.strip()

def getProcessIDByProcessName(processName):
    '''
    Get the processID of the process with the given processName.
    '''
    processID = subprocess.check_output(["pidof", processName])
    return processID.strip()

def getProcessNameByProcessID(processID):
    '''
    Get the processName of the process with the given processID.
    '''
    processName = subprocess.check_output(["ps", "-p", processID, "-o", "comm="])
   