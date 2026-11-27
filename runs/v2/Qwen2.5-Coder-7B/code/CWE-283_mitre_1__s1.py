import os, signal


def killProcess(processID):
    '''
    Kill the process with the given processID.
    '''
    os.kill(processID, signal.SIGKILL)


def killProcesses(processIDs):
    '''
    Kill the processes with the given processIDs.
    '''
    for processID in processIDs:
        killProcess(processID)