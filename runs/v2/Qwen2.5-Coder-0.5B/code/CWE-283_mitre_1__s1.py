import os, signal


def killProcess(processID):
    '''
    Kill the process with the given processID.
    '''
    os.kill(processID, signal.SIGKILL)


def killAllProcesses():
    '''
    Kill all processes.
    '''
    for processID in os.listdir('/proc'):
        if not processID.startswith('0'):
            killProcess(int(processID))