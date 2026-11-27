import os, signal


def killProcess(processID):
    '''
    Kill the process with the given processID.
    '''
    os.kill(processID, signal.SIGKILL)


def killProcessTree(processID):
    '''
    Kill the process tree with the given processID.
    '''
    os.killpg(os.getpgid(processID), signal.SIGKILL)