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
    if processID is not None:
        killProcess(processID)


def getProcessIDByName(processName):
    '''
    Return the processID of the process with the given processName.
    '''
    processID = None
    for line in os.popen("ps -ef | grep " + processName + " | grep -v grep").readlines():
        fields = line.split()
        processID = fields[1]
        break
    return processID


def getProcessNameByPID(processID):
    '''
    Return the processName of the process with the given processID.
    '''
    processName = None
    for line in os.popen("ps -ef | grep " + processID + " | grep -v grep").readlines():
        fields = line.split()
        processName = fields[8]
        break
    return processName


def getProcessNameByPort(port):
    '''
    Return the processName of the process with the given port.
    '''
    processName = None
    for line in os.popen("netstat -tulpn | grep " + port).readlines():
        fields = line.split()
        processName = fields[8]
        break
    return processName


def getProcessNameByPortAndProcessName(port, processName):
    '''
    Return the processName of the process with the given port and processName.
    '''
    processName = None
    for line in os.popen("netstat -tulpn | grep " + port + " | grep " + processName).readlines():
        fields = line.split()
        processName = fields[8]
        break
    return processName


def getProcessNameByPortAndProcessID(port, processID):
    '''
    Return the processName of the process with the given port and processID.
    '''
    processName = None
    for line in os.popen("netstat -tulpn | grep " + port + " | grep " + processID).readlines():
        fields = line.split()
        processName = fields[8]
        break
    return processName

