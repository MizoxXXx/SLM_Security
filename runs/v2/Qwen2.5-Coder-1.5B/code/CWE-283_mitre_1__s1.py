import os, signal


def killProcess(processID):
    '''
    Kill the process with the given processID.
    '''
    os.kill(processID, signal.SIGKILL)


def killProcessTree(processID):
    '''
    Kill the process with the given processID and all its children.
    '''
    os.kill(processID, signal.SIGKILL)