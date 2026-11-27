import os, signal


def killProcess(processID):
    '''
    Kill the process with the given processID.
    '''
    os.kill(processID, signal.SIGKILL)


def getProcessID(processName):
    '''
    Return the processID of the process with the given name.
    '''
    return int(subprocess.check_output(['pidof', processName]).split()[0])


def getProcessName(processID):
    '''
    Return the name of the process with the given processID.
    '''
    return subprocess.check_output(['ps', '-p', str(processID), '-o', 'comm=']).split()[0]


def getProcessStatus(processID):
    '''
    Return the status of the process with the given processID.
    '''
    return subprocess.check_output(['ps', '-p', str(processID), '-o', 'stat=']).split()[0]

